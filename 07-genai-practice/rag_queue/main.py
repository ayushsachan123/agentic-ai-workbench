from server import app
import uvicorn
from dotenv import load_dotenv

load_dotenv()

def main():
    # 127.0.0.1: this is a local demo, don't expose it on the network
    uvicorn.run(app, port=8000, host="127.0.0.1")

if __name__ == "__main__":
    main()
