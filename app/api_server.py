"""Local HTTP API for the document question-answering assistant."""

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from service import answer_question


HOST = "127.0.0.1"
PORT = 8000


class AssistantRequestHandler(BaseHTTPRequestHandler):
    def send_json(
        self,
        status_code: int,
        payload: dict[str, object],
    ) -> None:
        body = json.dumps(
            payload,
            ensure_ascii=False,
            indent=2,
        ).encode("utf-8")

        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        if self.path == "/health":
            self.send_json(
                200,
                {
                    "status": "ready",
                    "service": "document-question-answering",
                },
            )
            return

        self.send_json(
            404,
            {
                "status": "error",
                "message": "Unknown endpoint.",
            },
        )

    def do_POST(self) -> None:
        if self.path != "/ask":
            self.send_json(
                404,
                {
                    "status": "error",
                    "message": "Unknown endpoint.",
                },
            )
            return

        content_length = int(
            self.headers.get("Content-Length", "0")
        )
        raw_body = self.rfile.read(content_length)

        try:
            payload = json.loads(raw_body.decode("utf-8"))
        except json.JSONDecodeError:
            self.send_json(
                400,
                {
                    "status": "rejected",
                    "reason": "invalid_json",
                    "message": "Request body must be valid JSON.",
                },
            )
            return

        question = payload.get("question")

        if not isinstance(question, str):
            self.send_json(
                400,
                {
                    "status": "rejected",
                    "reason": "missing_question",
                    "message": (
                        'Request body must contain a string field '
                        '"question".'
                    ),
                },
            )
            return

        result = answer_question(question)

        response_status = (
            200 if result["status"] == "answered" else 422
        )
        self.send_json(response_status, result)

    def log_message(self, format_string: str, *args: object) -> None:
        print(f"api: {format_string % args}")


def main() -> None:
    server = ThreadingHTTPServer(
        (HOST, PORT),
        AssistantRequestHandler,
    )

    print(f"server: http://{HOST}:{PORT}")
    print("endpoints: GET /health, POST /ask")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nserver: stopping")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()