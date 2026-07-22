import os
import jwt
from functools import wraps
from flask import request, jsonify

def require_auth(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        auth_header = request.headers.get("Authorization", None)
        if not auth_header:
            return jsonify({"error": "Authorization header is missing"}), 401

        parts = auth_header.split()
        if parts[0].lower() != "bearer" or len(parts) != 2:
            return jsonify({"error": "Invalid authorization header format"}), 401

        token = parts[1]
        
        try:
            secret = os.getenv("JWT_SECRET")
            if not secret:
                return jsonify({"error": "Server configuration error: JWT_SECRET missing"}), 500
                
            decoded_token = jwt.decode(token, secret, algorithms=["HS256"])
            request.user = decoded_token
            
        except jwt.ExpiredSignatureError:
            print("AUTH ERROR: Token has expired")
            return jsonify({"error": "Token has expired"}), 401
        except jwt.InvalidTokenError as e:
            print(f"AUTH ERROR: Invalid token: {str(e)}")
            return jsonify({"error": f"Invalid token: {str(e)}"}), 401
        except Exception as e:
            print(f"AUTH ERROR: Authentication error: {str(e)}")
            return jsonify({"error": f"Authentication error: {str(e)}"}), 401

        return f(*args, **kwargs)
    return decorated
