from typing import Optional, List, Union, Any, Dict

class SemanticRouter:
    def __init__(
            self
    ):
        pass

    def add_route(self, questions: List[str], target: str):
        pass


    def route(self, question: str):
        pass


if __name__ == "__main__":
    router = SemanticRouter()
    router.add_route(
        questions=["Hi, good morning", "Hi, good afternoon"],
        target="greeting"
    )
    router.add_route(
        questions=["如何退货"],
        target="refund"
    )

    router("Hi, good morning")