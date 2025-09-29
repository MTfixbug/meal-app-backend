"""
FastAPI Random Meal Suggestion API

This module provides a REST API endpoint for suggesting random meals based on diet type.
The API is designed to be stateless and deployed on Vercel as a serverless function.

Note: Anti-repetition logic (preventing same meals in last 3 suggestions) should be 
implemented on the frontend using localStorage, not on the backend to maintain stateless design.
"""

import random
from typing import Optional, Dict, List, Any
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

# Import meal data from our database module
from data.meal_database import MON_MAN_CHINH, MON_MAN_RAU, MON_CHAY

# Pydantic Models for API responses
class Dish(BaseModel):
    """
    Model representing a single dish with its details.
    
    Attributes:
        ten_mon: Name of the dish in Vietnamese
        nguyen_lieu: List of ingredients required
        cach_lam: List of cooking steps
    """
    ten_mon: str = Field(..., description="Name of the dish")
    nguyen_lieu: List[str] = Field(..., description="List of ingredients")
    cach_lam: List[str] = Field(..., description="List of cooking steps")


class MealSuggestionResponse(BaseModel):
    """
    Model for the meal suggestion API response.
    
    For "man" (meat) diet: includes both main_dish and side_dish
    For "chay" (vegetarian) diet: includes only main_dish, side_dish is None
    
    Attributes:
        main_dish: The primary dish suggestion
        side_dish: Optional side dish (for meat meals only)
    """
    main_dish: Dish = Field(..., description="The main dish suggestion")
    side_dish: Optional[Dish] = Field(None, description="Side dish (vegetables) for meat meals")


# Initialize FastAPI application
app = FastAPI(
    title="Random Meal Suggestion API",
    description="API for suggesting random Vietnamese meals based on diet preference",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc"
)

# Configure CORS middleware to allow requests from any origin
# This is necessary for frontend applications hosted on GitHub Pages or other domains
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for maximum compatibility
    allow_credentials=True,
    allow_methods=["*"],  # Allow all HTTP methods
    allow_headers=["*"],  # Allow all headers
)


def get_random_dish(dish_list: List[Dict[str, Any]]) -> Dish:
    """
    Select a random dish from the provided list and return as Dish model.
    
    Args:
        dish_list: List of dish dictionaries from the database
        
    Returns:
        Dish: A Pydantic model instance of the selected dish
        
    Raises:
        ValueError: If dish_list is empty
    """
    if not dish_list:
        raise ValueError("Dish list cannot be empty")
    
    selected_dish = random.choice(dish_list)
    return Dish(**selected_dish)


@app.get("/api/suggest-meal", response_model=MealSuggestionResponse)
async def suggest_meal(
    diet_type: str = Query(
        ..., 
        description="Type of diet preference: 'man' for meat dishes or 'chay' for vegetarian",
        regex="^(man|chay)$"
    )
) -> MealSuggestionResponse:
    """
    Suggest a random meal based on diet type preference.
    
    This endpoint provides meal suggestions based on the diet_type parameter:
    - "man": Returns a random meat/fish main dish + a random vegetable side dish
    - "chay": Returns a random vegetarian main dish only
    
    The API is stateless by design. Any logic to prevent repeated suggestions
    should be implemented on the frontend using browser localStorage.
    
    Args:
        diet_type: Must be either "man" (meat) or "chay" (vegetarian)
        
    Returns:
        MealSuggestionResponse: Contains main_dish and optionally side_dish
        
    Raises:
        HTTPException: 400 Bad Request if diet_type is invalid
    """
    try:
        if diet_type == "man":
            # For meat diet: select random main dish and random vegetable side dish
            main_dish = get_random_dish(MON_MAN_CHINH)
            side_dish = get_random_dish(MON_MAN_RAU)
            
            return MealSuggestionResponse(
                main_dish=main_dish,
                side_dish=side_dish
            )
            
        elif diet_type == "chay":
            # For vegetarian diet: select only main dish, no side dish
            main_dish = get_random_dish(MON_CHAY)
            
            return MealSuggestionResponse(
                main_dish=main_dish,
                side_dish=None
            )
            
        else:
            # This should not happen due to regex validation, but include for safety
            raise HTTPException(
                status_code=400,
                detail={
                    "error": "Invalid diet_type",
                    "message": "diet_type must be either 'man' (meat) or 'chay' (vegetarian)",
                    "received": diet_type
                }
            )
            
    except ValueError as e:
        # Handle case where dish lists are empty (shouldn't happen with our data)
        raise HTTPException(
            status_code=500,
            detail={
                "error": "Internal server error",
                "message": "No dishes available for the requested diet type",
                "details": str(e)
            }
        )
    except Exception as e:
        # Handle any other unexpected errors
        raise HTTPException(
            status_code=500,
            detail={
                "error": "Internal server error",
                "message": "An unexpected error occurred while processing your request",
                "details": str(e)
            }
        )


@app.get("/api/health")
async def health_check() -> Dict[str, str]:
    """
    Health check endpoint to verify API is running.
    
    Returns:
        dict: Simple status message
    """
    return {"status": "healthy", "message": "Random Meal Suggestion API is running"}


@app.get("/")
async def root() -> Dict[str, str]:
    """
    Root endpoint providing basic API information and health check.
    
    Returns:
        dict: API information and usage instructions
    """
    return {
        "message": "🍽️ Random Meal Suggestion API",
        "version": "1.0.0",
        "status": "healthy",
        "endpoints": {
            "suggest_meal": "/api/suggest-meal?diet_type=man or /api/suggest-meal?diet_type=chay",
            "health": "/api/health",
            "docs": "/api/docs"
        },
        "diet_types": {
            "man": "Meat dishes (main + side dish)",
            "chay": "Vegetarian dishes (main only)"
        }
    }


# This is required for Vercel deployment
# Vercel will look for 'app' variable in this module
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)