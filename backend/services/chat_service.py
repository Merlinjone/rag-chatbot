class ChatService:

    @staticmethod
    def process(question: str):

        return {
            "question": question,
            "response": f"You asked: {question}"
        }