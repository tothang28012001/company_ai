from fastapi import APIRouter, HTTPException, Depends
from backend.api.schemas import ChatRequest, ChatResponse, Source
from backend.rag.retriever import Retriever
from backend.rag.generator import Generator

router = APIRouter()

# Instantiate global instances (Singleton pattern for Phase 1)
# TODO: Move to dependency injection for better testing
retriever = Retriever()
generator = Generator()

@router.get("/health")
async def health_check():
    return {"status": "ok", "service": "company-ai-backend"}

@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    """
    Main RAG endpoint.
    1. Retrieve relevant docs
    2. Generate answer using Groq
    """
    try:
        query = request.query
        
        # 1. Retrieve
        # We manually call search first to get metadata for the response
        raw_results = retriever.vector_store.search(query, k=3)
        context_text = ""
        sources_response = []
        
        if raw_results:
            for res in raw_results:
                context_text += f"-- Source: {res['source']} --\n{res['content']}\n\n"
                sources_response.append(Source(
                    source=res['source'], 
                    content=res['content'],
                    score=res['score']
                ))

        # 2. Generate
        answer = generator.generate_answer(query, context_text)

        return ChatResponse(
            answer=answer,
            sources=sources_response
        )

    except Exception as e:
        print(f"Error in chat endpoint: {e}")
        raise HTTPException(status_code=500, detail=str(e))