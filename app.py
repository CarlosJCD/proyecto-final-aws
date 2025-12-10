from dotenv import load_dotenv
load_dotenv()

from frameworks.flask_app import create_app
from database import Base,engine
import os
from entities import alumno, profesor

app = create_app()
Base.metadata.create_all(bind=engine)


if __name__ == "__main__":
    app.run(debug=True)