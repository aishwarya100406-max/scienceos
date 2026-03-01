"""
Load demo papers into the database for testing
"""
import asyncio
from datetime import datetime
from models.paper import Paper, Author, PaperSource
from engines.vector_store import VectorStore

# Demo papers about AI and science
DEMO_PAPERS = [
    {
        "id": "demo_1",
        "title": "Attention Is All You Need",
        "abstract": "The dominant sequence transduction models are based on complex recurrent or convolutional neural networks. We propose a new simple network architecture, the Transformer, based solely on attention mechanisms, dispensing with recurrence and convolutions entirely.",
        "authors": ["Vaswani et al."],
        "categories": ["cs.LG", "cs.CL"],
        "source": "arxiv"
    },
    {
        "id": "demo_2",
        "title": "BERT: Pre-training of Deep Bidirectional Transformers",
        "abstract": "We introduce a new language representation model called BERT, which stands for Bidirectional Encoder Representations from Transformers. BERT is designed to pre-train deep bidirectional representations from unlabeled text by jointly conditioning on both left and right context.",
        "authors": ["Devlin et al."],
        "categories": ["cs.CL"],
        "source": "arxiv"
    },
    {
        "id": "demo_3",
        "title": "Deep Learning for Drug Discovery",
        "abstract": "Deep learning has emerged as a powerful tool in drug discovery, enabling the prediction of molecular properties, generation of novel compounds, and optimization of drug candidates. This review discusses recent advances and future directions.",
        "authors": ["Chen et al."],
        "categories": ["q-bio.QM", "cs.LG"],
        "source": "arxiv"
    },
    {
        "id": "demo_4",
        "title": "Quantum Computing for Machine Learning",
        "abstract": "Quantum computers promise to revolutionize machine learning by providing exponential speedups for certain algorithms. We explore quantum algorithms for classification, clustering, and optimization problems.",
        "authors": ["Biamonte et al."],
        "categories": ["quant-ph", "cs.LG"],
        "source": "arxiv"
    },
    {
        "id": "demo_5",
        "title": "CRISPR Gene Editing: Recent Advances",
        "abstract": "CRISPR-Cas9 technology has transformed genetic engineering. Recent developments include base editing, prime editing, and applications in treating genetic diseases. We review the current state and future potential.",
        "authors": ["Doudna et al."],
        "categories": ["q-bio.GN"],
        "source": "pubmed"
    },
    {
        "id": "demo_6",
        "title": "Climate Change and Machine Learning",
        "abstract": "Machine learning offers powerful tools for understanding and mitigating climate change. Applications include climate modeling, renewable energy optimization, and carbon capture technologies.",
        "authors": ["Rolnick et al."],
        "categories": ["physics.ao-ph", "cs.LG"],
        "source": "arxiv"
    },
    {
        "id": "demo_7",
        "title": "Neural Architecture Search",
        "abstract": "Neural Architecture Search (NAS) automates the design of neural networks. We present methods for efficiently searching the architecture space and demonstrate state-of-the-art results on image classification and language tasks.",
        "authors": ["Zoph et al."],
        "categories": ["cs.LG", "cs.NE"],
        "source": "arxiv"
    },
    {
        "id": "demo_8",
        "title": "Protein Folding with AlphaFold",
        "abstract": "AlphaFold represents a breakthrough in predicting protein structures from amino acid sequences. Using deep learning and attention mechanisms, it achieves near-experimental accuracy, revolutionizing structural biology.",
        "authors": ["Jumper et al."],
        "categories": ["q-bio.BM", "cs.LG"],
        "source": "pubmed"
    },
    {
        "id": "demo_9",
        "title": "Multiple Sclerosis: Pathogenesis and Treatment",
        "abstract": "Multiple sclerosis (MS) is a chronic autoimmune disease affecting the central nervous system. This review discusses the pathophysiology of MS, including demyelination, inflammation, and neurodegeneration. Current treatments include disease-modifying therapies, immunomodulators, and emerging cell-based therapies.",
        "authors": ["Thompson et al."],
        "categories": ["q-bio.TO", "q-bio.NC"],
        "source": "pubmed"
    },
    {
        "id": "demo_10",
        "title": "Alzheimer's Disease: Mechanisms and Therapeutic Strategies",
        "abstract": "Alzheimer's disease is characterized by progressive cognitive decline and neurodegeneration. Key pathological features include amyloid-beta plaques, tau tangles, and synaptic loss. We review current understanding of disease mechanisms and discuss therapeutic approaches including immunotherapy, tau-targeting drugs, and lifestyle interventions.",
        "authors": ["Selkoe et al."],
        "categories": ["q-bio.NC", "q-bio.TO"],
        "source": "pubmed"
    },
    {
        "id": "demo_11",
        "title": "Cancer Immunotherapy: CAR-T Cells and Checkpoint Inhibitors",
        "abstract": "Cancer immunotherapy has revolutionized oncology. CAR-T cell therapy shows remarkable efficacy in hematologic malignancies, while checkpoint inhibitors like anti-PD-1 and anti-CTLA-4 antibodies have transformed treatment of solid tumors. We discuss mechanisms, clinical applications, and future directions.",
        "authors": ["June et al."],
        "categories": ["q-bio.TO", "q-bio.CB"],
        "source": "pubmed"
    },
    {
        "id": "demo_12",
        "title": "COVID-19: Virology, Pathogenesis, and Vaccines",
        "abstract": "SARS-CoV-2 caused the COVID-19 pandemic. This review covers viral structure, transmission mechanisms, immune responses, and disease pathogenesis. We discuss vaccine development including mRNA vaccines, viral vector vaccines, and their efficacy against emerging variants.",
        "authors": ["Fauci et al."],
        "categories": ["q-bio.PE", "q-bio.BM"],
        "source": "pubmed"
    },
    {
        "id": "demo_13",
        "title": "Diabetes Mellitus: Molecular Mechanisms and Precision Medicine",
        "abstract": "Diabetes mellitus encompasses metabolic disorders characterized by hyperglycemia. Type 1 diabetes involves autoimmune destruction of pancreatic beta cells, while type 2 diabetes results from insulin resistance. We review molecular mechanisms, genetic factors, and personalized treatment approaches including continuous glucose monitoring and closed-loop insulin delivery.",
        "authors": ["Kahn et al."],
        "categories": ["q-bio.TO", "q-bio.QM"],
        "source": "pubmed"
    },
    {
        "id": "demo_14",
        "title": "Cardiovascular Disease: Risk Factors and Prevention",
        "abstract": "Cardiovascular disease remains the leading cause of mortality worldwide. Major risk factors include hypertension, dyslipidemia, diabetes, smoking, and obesity. We discuss pathophysiology of atherosclerosis, myocardial infarction, and heart failure, along with evidence-based prevention strategies and emerging therapies.",
        "authors": ["Libby et al."],
        "categories": ["q-bio.TO", "physics.med-ph"],
        "source": "pubmed"
    },
    {
        "id": "demo_15",
        "title": "Parkinson's Disease: Neurodegeneration and Neuroprotection",
        "abstract": "Parkinson's disease is characterized by progressive loss of dopaminergic neurons and accumulation of alpha-synuclein aggregates. Clinical features include motor symptoms (tremor, rigidity, bradykinesia) and non-motor symptoms. We review disease mechanisms, current treatments including levodopa and deep brain stimulation, and neuroprotective strategies under investigation.",
        "authors": ["Kalia et al."],
        "categories": ["q-bio.NC", "q-bio.TO"],
        "source": "pubmed"
    }
]

async def load_demo_data():
    """Load demo papers into vector store"""
    print("🔄 Loading demo papers into database...")
    
    vector_store = VectorStore()
    
    for paper_data in DEMO_PAPERS:
        paper = Paper(
            id=paper_data["id"],
            title=paper_data["title"],
            abstract=paper_data["abstract"],
            authors=[Author(name=name) for name in paper_data["authors"]],
            source=PaperSource(paper_data["source"]),
            source_id=paper_data["id"],
            url=f"https://example.com/{paper_data['id']}",
            categories=paper_data["categories"],
            published_date=datetime.now(),
            citations=[],
            cited_by=[]
        )
        
        await vector_store.add_paper(paper)
        print(f"✅ Added: {paper.title}")
    
    print(f"\n🎉 Successfully loaded {len(DEMO_PAPERS)} demo papers!")
    print("You can now use Search and Hypothesis features!")

if __name__ == "__main__":
    asyncio.run(load_demo_data())
