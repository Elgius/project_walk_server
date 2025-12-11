# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Walk & Earn API - A FastAPI backend for a step-tracking rewards application. Users earn points by reaching step milestones and can redeem those points for rewards.

## Commands

### Run Development Server
```bash
uvicorn main:app --reload
```

### Run with Docker
```bash
docker build -t walk-and-earn .
docker run -p 8000:8000 walk-and-earn
```

### Install Dependencies
```bash
pip install -r requirements.txt
```

## Architecture

### Layer Structure
- **Routers** (`app/routers/`): FastAPI route definitions, handle HTTP requests and return `APIResponse`
- **Services** (`app/services/`): Business logic layer (currently stubbed with `pass`)
- **Models** (`app/models/`): Pydantic models for request/response validation

### API Domains
| Domain | Router | Service | Purpose |
|--------|--------|---------|---------|
| Users | `users.py` | `user_service.py` | User creation and retrieval |
| Milestones | `milestones.py` | `milestone_service.py` | Step milestones and claiming |
| Rewards | `rewards.py` | `reward_service.py` | Available rewards and redemption |
| Points | `points.py` | `points_service.py` | Point balance and accumulation |

### Response Pattern
All endpoints return `APIResponse` with structure:
```python
{
    "success": bool,
    "data": Optional[Any],
    "error": Optional[{"message": str, "code": str}]
}
```

### Database Schema
SQL files in `sql/` define PostgreSQL tables:
- `users`: user_id (UUID), display_name, points, created_at
- `milestones`: step thresholds and point rewards
- `milestone_claims`: tracks which milestones users have claimed
- `rewards`: redeemable items with point costs
- `redemptions`: tracks reward redemptions by users

Run `sql/seed_data.sql` to populate initial milestones and rewards.
