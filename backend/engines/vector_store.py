"""
Vector Store for semantic search using ChromaDB
"""
import logging
from typing import List, Dict, Any, Optional
import chromadb
from chromadb.config import Settings as ChromaSettings

from core.config import settings
from engines.llm_engine import LLMEngine
from models.paper import Paper

logger = logging.getLogger(__name__)


class VectorStore:
    """Vector database for semantic search"""
    
    def __init__(self):
        self.llm_engine = LLMEngine()
        
        # Initialize ChromaDB with persistence
        self.client = chromadb.PersistentClient(
            path=settings.CHROMA_PERSIST_DIR
        )
        
        # Get or create collection
        self.collection = self.client.get_or_create_collection(
            name=settings.CHROMA_COLLECTION_NAME,
            metadata={"description": "Scientific papers collection"}
        )
        
        logger.info(f"Initialized vector store with {self.collection.count()} documents")
    
    async def add_paper(self, paper: Paper):
        """Add a paper to the vector store"""
        
        try:
            # Generate embedding for abstract
            embeddings = await self.llm_engine.generate_embeddings([paper.abstract])
            
            # Prepare metadata
            metadata = {
                "title": paper.title,
                "source": paper.source.value,
                "source_id": paper.source_id,
                "url": paper.url or "",
                "published_date": paper.published_date.isoformat() if paper.published_date else "",
                "categories": ",".join(paper.categories),
                "authors": ",".join([a.name for a in paper.authors])
            }
            
            # Add to collection
            self.collection.add(
                ids=[paper.id],
                embeddings=embeddings,
                documents=[paper.abstract],
                metadatas=[metadata]
            )
            
            logger.debug(f"Added paper {paper.id} to vector store")
            
        except Exception as e:
            logger.error(f"Error adding paper to vector store: {str(e)}")
            raise
    
    async def search(
        self,
        query: str,
        limit: int = 20,
        filters: Optional[Dict[str, Any]] = None,
        min_similarity: float = 0.3  # Minimum similarity threshold
    ) -> List[Dict[str, Any]]:
        """Search for papers using semantic similarity"""
        
        try:
            # Generate query embedding
            query_embeddings = await self.llm_engine.generate_embeddings([query])
            
            # Build where clause for filters
            where = {}
            if filters:
                if filters.get("source"):
                    where["source"] = filters["source"]
            
            # Search
            results = self.collection.query(
                query_embeddings=query_embeddings,
                n_results=limit,
                where=where if where else None
            )
            
            # Format results and filter by similarity
            papers = []
            if results['ids'] and results['ids'][0]:
                for i in range(len(results['ids'][0])):
                    # Calculate similarity score (1 - distance)
                    distance = results['distances'][0][i] if 'distances' in results else 0
                    similarity = 1 - (distance / 2)  # Normalize to 0-1 range
                    
                    # Only include results above threshold
                    if similarity >= min_similarity:
                        paper_data = {
                            "id": results['ids'][0][i],
                            "title": results['metadatas'][0][i].get('title', ''),
                            "abstract": results['documents'][0][i],
                            "source": results['metadatas'][0][i].get('source', ''),
                            "url": results['metadatas'][0][i].get('url', ''),
                            "distance": distance,
                            "similarity": round(similarity, 3),
                            "authors": [{"name": name} for name in results['metadatas'][0][i].get('authors', '').split(',') if name],
                            "source_id": results['metadatas'][0][i].get('source_id', ''),
                            "categories": results['metadatas'][0][i].get('categories', '').split(','),
                            "citations": [],
                            "cited_by": []
                        }
                        papers.append(paper_data)
            
            logger.info(f"Search for '{query}' returned {len(papers)} papers (filtered from {len(results['ids'][0]) if results['ids'] else 0})")
            return papers
            
        except Exception as e:
            logger.error(f"Error searching vector store: {str(e)}")
            raise
    
    async def get_by_id(self, paper_id: str) -> Optional[Paper]:
        """Get a paper by ID"""
        
        try:
            result = self.collection.get(ids=[paper_id])
            
            if not result['ids']:
                return None
            
            metadata = result['metadatas'][0]
            
            from models.paper import Author, PaperSource
            
            paper = Paper(
                id=result['ids'][0],
                title=metadata.get('title', ''),
                abstract=result['documents'][0],
                authors=[Author(name=name) for name in metadata.get('authors', '').split(',') if name],
                source=PaperSource(metadata.get('source', 'manual')),
                source_id=metadata.get('source_id', ''),
                url=metadata.get('url'),
                categories=metadata.get('categories', '').split(','),
                citations=[],
                cited_by=[]
            )
            
            return paper
            
        except Exception as e:
            logger.error(f"Error getting paper by ID: {str(e)}")
            return None
    
    async def find_similar(self, paper_id: str, limit: int = 10) -> List[Dict[str, Any]]:
        """Find papers similar to the given paper"""
        
        try:
            # Get the paper's embedding
            result = self.collection.get(ids=[paper_id], include=['embeddings'])
            
            if not result['ids']:
                return []
            
            embedding = result['embeddings'][0]
            
            # Search using the embedding
            results = self.collection.query(
                query_embeddings=[embedding],
                n_results=limit + 1  # +1 to account for the paper itself
            )
            
            # Format and return results (excluding the original paper)
            papers = []
            if results['ids'] and results['ids'][0]:
                for i in range(len(results['ids'][0])):
                    if results['ids'][0][i] != paper_id:
                        paper_data = {
                            "id": results['ids'][0][i],
                            "title": results['metadatas'][0][i].get('title', ''),
                            "abstract": results['documents'][0][i],
                            "distance": results['distances'][0][i] if 'distances' in results else 0
                        }
                        papers.append(paper_data)
            
            return papers[:limit]
            
        except Exception as e:
            logger.error(f"Error finding similar papers: {str(e)}")
            raise
    
    async def get_stats(self) -> Dict[str, Any]:
        """Get database statistics"""
        
        try:
            count = self.collection.count()
            
            # Get all metadata to compute stats
            all_data = self.collection.get()
            
            sources = {}
            categories = {}
            
            if all_data['metadatas']:
                for metadata in all_data['metadatas']:
                    source = metadata.get('source', 'unknown')
                    sources[source] = sources.get(source, 0) + 1
                    
                    cats = metadata.get('categories', '').split(',')
                    for cat in cats:
                        if cat:
                            categories[cat] = categories.get(cat, 0) + 1
            
            return {
                "total_papers": count,
                "sources": sources,
                "categories": categories,
                "date_range": {}  # Would compute from dates
            }
            
        except Exception as e:
            logger.error(f"Error getting stats: {str(e)}")
            return {"total_papers": 0, "sources": {}, "categories": {}}
