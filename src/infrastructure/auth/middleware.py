from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials


security = HTTPBearer(auto_error=False)


def get_bearer_dependency(expected_token: str):
    async def verify_bearer_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
        if (
            credentials is None
            or credentials.scheme.lower() != "bearer"
            or credentials.credentials != expected_token
        ):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid or missing Bearer token",
            )
    return verify_bearer_token