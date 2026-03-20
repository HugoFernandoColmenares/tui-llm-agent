class LLMAgent:
    def __init__(self, llm_client, code_executor):
        self.llm = llm_client
        self.executor = code_executor

    def handle_input(self, user_input):
        # Lógica de comandos centralizada
        if user_input.startswith("!python"):
            code = user_input[7:].strip()
            result = self.executor.execute(code)
            return f"💻 [Output]\n{result['output']}" if result['success'] else f"❌ [Error]\n{result['error']}"
        
        return self.llm.generate(user_input)