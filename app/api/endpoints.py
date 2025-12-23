from fastapi import APIRouter, Depends, HTTPException, Request
from app.core.security import create_access_token, get_current_user, limiter
from app.models import Token, AnalysisResponse
from app.services.market_analyzer import analyzer
from datetime import timedelta

router = APIRouter()

@router.post("/token", response_model=Token)
@limiter.limit("5/minute")
async def login_for_access_token(request: Request):
    """
    Guest login to get an access token.
    Simple implementation: Returns a token for a 'guest' user.
    """
    access_token_expires = timedelta(minutes=30)
    access_token = create_access_token(
        data={"sub": "guest_user"}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}

@router.get("/analyze/{sector}", response_model=AnalysisResponse)
@limiter.limit("5/minute")
async def analyze_sector(
    request: Request,
    sector: str, 
    current_user: str = Depends(get_current_user)
):
    """
    Analyze a specific sector. Requires Authentication.
    """
    from fastapi.concurrency import run_in_threadpool

    # 1. Gather Data (Run synchronous DDGS in a threadpool)
    search_results = await run_in_threadpool(analyzer.search_market_data, sector)
    
    # 2. Analyze with LLM
    report = await analyzer.generate_report(sector, search_results)
    
    return AnalysisResponse(
        sector=sector,
        report=report,
        sources_count=len(search_results)
    )
