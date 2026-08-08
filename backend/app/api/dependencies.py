from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.core.security import decode_access_token


security = HTTPBearer()


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    token = credentials.credentials

    print("\n================ AUTH DEBUG ================")
    print("TOKEN RECEIVED:", bool(token))

    payload = decode_access_token(token)

    print("TOKEN PAYLOAD:", payload)
    print("============================================\n")

    if not payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token"
        )

    user_id = payload.get("sub")
    customer_id = payload.get("customer_id")

    print("USER ID:", user_id)
    print("CUSTOMER ID:", customer_id)

    if not user_id:
        raise HTTPException(
            status_code=401,
            detail="User ID missing from token"
        )

    if not customer_id:
        raise HTTPException(
            status_code=401,
            detail="Customer ID missing from token"
        )

    return {
        "user_id": user_id,
        "customer_id": str(customer_id)
    }