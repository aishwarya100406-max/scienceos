"""
Production data ingestion script
Loads papers from ArXiv into the database
"""
import asyncio
import argparse
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from services.literature_service import LiteratureService
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


DOMAIN_QUERIES = {
    "machine_learning": {
        "query": "machine learning OR deep learning OR neural networks",
        "categories": ["cs.LG", "cs.AI", "stat.ML"]
    },
    "quantum_computing": {
        "query": "quantum computing OR quantum algorithms OR quantum machine learning",
        "categories": ["quant-ph", "cs.ET"]
    },
    "genetics": {
        "query": "genetics OR genomics OR CRISPR OR gene editing",
        "categories": ["q-bio.GN", "q-bio.QM"]
    },
    "drug_discovery": {
        "query": "drug discovery OR pharmaceutical OR molecular design",
        "categories": ["q-bio.QM", "physics.chem-ph"]
    },
    "climate_science": {
        "query": "climate change OR global warming OR carbon emissions",
        "categories": ["physics.ao-ph", "physics.geo-ph"]
    },
    "neuroscience": {
        "query": "neuroscience OR brain OR neural networks biological",
        "categories": ["q-bio.NC", "q-bio.QM"]
    },
    "robotics": {
        "query": "robotics OR autonomous systems OR robot learning",
        "categories": ["cs.RO", "cs.AI"]
    },
    "nlp": {
        "query": "natural language processing OR language models OR transformers",
        "categories": ["cs.CL", "cs.AI"]
    },
    "computer_vision": {
        "query": "computer vision OR image recognition OR object detection",
        "categories": ["cs.CV", "cs.AI"]
    },
    "bioinformatics": {
        "query": "bioinformatics OR computational biology OR protein structure",
        "categories": ["q-bio.QM", "q-bio.BM"]
    },
    "operating_systems": {
        "query": "operating systems OR OS design OR kernel OR scheduling",
        "categories": ["cs.OS", "cs.DC"]
    },
    "computer_networks": {
        "query": "computer networks OR network protocols OR TCP IP OR routing",
        "categories": ["cs.NI", "cs.DC"]
    },
    "diseases": {
        "query": "disease OR pathology OR infectious disease OR epidemiology",
        "categories": ["q-bio.PE", "q-bio.QM", "q-bio.TO"]
    },
    "aerospace": {
        "query": "aerospace OR aerodynamics OR spacecraft OR flight dynamics",
        "categories": ["physics.flu-dyn", "physics.space-ph"]
    },
    "literature_analysis": {
        "query": "literature analysis OR text mining OR digital humanities",
        "categories": ["cs.CL", "cs.DL"]
    },
    "art_analysis": {
        "query": "art analysis OR painting analysis OR computer vision art OR style transfer",
        "categories": ["cs.CV", "cs.MM"]
    },
    "music_analysis": {
        "query": "music analysis OR audio processing OR singing voice OR music generation",
        "categories": ["cs.SD", "cs.MM", "eess.AS"]
    },
    "computer_architecture": {
        "query": "computer architecture OR processor design OR hardware OR VLSI",
        "categories": ["cs.AR", "cs.PF"]
    },
    "theory_of_computation": {
        "query": "theory of computation OR algorithms OR complexity theory OR automata",
        "categories": ["cs.CC", "cs.DS", "cs.FL"]
    }
}


async def ingest_domain(domain: str, max_results: int = 500):
    """Ingest papers for a specific domain"""
    
    if domain not in DOMAIN_QUERIES:
        logger.error(f"Unknown domain: {domain}")
        logger.info(f"Available domains: {', '.join(DOMAIN_QUERIES.keys())}")
        return
    
    config = DOMAIN_QUERIES[domain]
    logger.info(f"📚 Ingesting papers for domain: {domain}")
    logger.info(f"Query: {config['query']}")
    logger.info(f"Max results: {max_results}")
    
    service = LiteratureService()
    
    try:
        result = await service.ingest_arxiv(
            query=config['query'],
            max_results=max_results,
            categories=config['categories']
        )
        
        logger.info(f"✅ Successfully ingested {result['count']} papers!")
        
    except Exception as e:
        logger.error(f"❌ Error ingesting papers: {str(e)}")
        raise


async def ingest_all_domains(papers_per_domain: int = 200):
    """Ingest papers from all domains"""
    logger.info("🚀 Starting full database ingestion...")
    logger.info(f"Loading {papers_per_domain} papers per domain")
    
    total_papers = 0
    
    for domain in DOMAIN_QUERIES.keys():
        try:
            logger.info(f"\n{'='*60}")
            await ingest_domain(domain, papers_per_domain)
            total_papers += papers_per_domain
            logger.info(f"Progress: {total_papers} papers loaded so far")
            
            # Small delay to avoid rate limits
            await asyncio.sleep(2)
            
        except Exception as e:
            logger.error(f"Failed to ingest {domain}: {str(e)}")
            continue
    
    logger.info(f"\n{'='*60}")
    logger.info(f"🎉 Ingestion complete! Total papers: {total_papers}")


async def ingest_custom(query: str, max_results: int = 100):
    """Ingest papers with custom query"""
    logger.info(f"📚 Ingesting papers with custom query: {query}")
    
    service = LiteratureService()
    
    try:
        result = await service.ingest_arxiv(
            query=query,
            max_results=max_results,
            categories=None
        )
        
        logger.info(f"✅ Successfully ingested {result['count']} papers!")
        
    except Exception as e:
        logger.error(f"❌ Error ingesting papers: {str(e)}")
        raise


def main():
    parser = argparse.ArgumentParser(
        description="Ingest scientific papers into ScienceOS database"
    )
    
    parser.add_argument(
        "--domain",
        type=str,
        help=f"Domain to ingest. Options: {', '.join(DOMAIN_QUERIES.keys())}"
    )
    
    parser.add_argument(
        "--all",
        action="store_true",
        help="Ingest papers from all domains"
    )
    
    parser.add_argument(
        "--custom",
        type=str,
        help="Custom search query"
    )
    
    parser.add_argument(
        "--count",
        type=int,
        default=500,
        help="Number of papers to ingest (default: 500)"
    )
    
    parser.add_argument(
        "--list-domains",
        action="store_true",
        help="List available domains"
    )
    
    args = parser.parse_args()
    
    if args.list_domains:
        print("\n📚 Available domains:")
        for domain, config in DOMAIN_QUERIES.items():
            print(f"\n  {domain}:")
            print(f"    Query: {config['query']}")
            print(f"    Categories: {', '.join(config['categories'])}")
        return
    
    if args.all:
        asyncio.run(ingest_all_domains(args.count))
    elif args.domain:
        asyncio.run(ingest_domain(args.domain, args.count))
    elif args.custom:
        asyncio.run(ingest_custom(args.custom, args.count))
    else:
        parser.print_help()
        print("\n💡 Examples:")
        print("  python ingest_papers.py --domain machine_learning --count 1000")
        print("  python ingest_papers.py --all --count 200")
        print("  python ingest_papers.py --custom 'quantum entanglement' --count 100")
        print("  python ingest_papers.py --list-domains")


if __name__ == "__main__":
    main()
