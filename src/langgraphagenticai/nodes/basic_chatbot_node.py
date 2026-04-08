from src.langgraphagenticai.state.state import State
from langchain_core.messages import AIMessage

class BasicChatbotNode:
    """
    Basic Chatbot login implementation
    """
    def __init__(self,model):
        self.llm=model

    def process(self,state:State)->dict:
        """
        Processes the input state and generates a chatbot response.
        """
        try:
            # Check if it's a chat model or regular LLM
            if 'Chat' in self.llm.__class__.__name__:
                # Chat models can handle message objects directly
                response = self.llm.invoke(state['messages'])
            else:
                # Regular LLMs need string input
                prompt = "\n".join([msg.content for msg in state['messages'] if hasattr(msg, 'content')])
                response_text = self.llm.invoke(prompt)
                response = AIMessage(content=response_text)
        except StopIteration:
            raise ValueError("The selected model is not available for inference. Please check your API token permissions or choose a different model.")
        
        return {"messages": response}

