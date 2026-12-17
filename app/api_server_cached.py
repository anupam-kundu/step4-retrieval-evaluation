"""Experimental API server using cached passage embeddings."""

import api_server
from service_cached import answer_question


api_server.answer_question = answer_question


if __name__ == "__main__":
    api_server.main()