"""Loan EMI Calculator API.

A small FastAPI service used to demonstrate a GitLab CI/CD pipeline
(test -> security scan -> Docker build).
"""

from fastapi import FastAPI, HTTPException, Query

app = FastAPI(title="Loan EMI Calculator API", version="1.0.0")


def calculate_emi(principal: float, annual_rate: float, months: int) -> float:
    """Return the monthly EMI for a reducing-balance loan.

    EMI = P * r * (1 + r)^n / ((1 + r)^n - 1), where r is the monthly rate.
    """
    if principal <= 0:
        raise ValueError("principal must be greater than 0")
    if annual_rate < 0:
        raise ValueError("annual_rate cannot be negative")
    if months <= 0:
        raise ValueError("months must be greater than 0")

    monthly_rate = annual_rate / 12 / 100
    if monthly_rate == 0:
        return round(principal / months, 2)

    growth = (1 + monthly_rate) ** months
    emi = principal * monthly_rate * growth / (growth - 1)
    return round(emi, 2)


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.get("/emi")
def emi(
    principal: float = Query(..., gt=0, description="Loan amount in INR"),
    annual_rate: float = Query(..., ge=0, le=100, description="Annual interest rate in %"),
    months: int = Query(..., gt=0, le=360, description="Loan tenure in months"),
) -> dict:
    try:
        monthly = calculate_emi(principal, annual_rate, months)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    total_payable = round(monthly * months, 2)
    return {
        "principal": principal,
        "annual_rate": annual_rate,
        "months": months,
        "emi": monthly,
        "total_payable": total_payable,
        "total_interest": round(total_payable - principal, 2),
    }
