import openai
from typing import List, Dict

class GPTHandler:
    def __init__(self, api_key: str):
        self.client = openai.OpenAI(api_key=api_key)

    def generate_response(self, messages: List[Dict[str, str]]) -> str:
        """
        Generates a response from the GPT model based on the conversation history.
        """
        try:
            system_prompt = {
                "role": "system",
                "content": "You are an expert Business Analyst specializing in Pharmaceutical workflows and Patient Safety. "
                           "Your goal is to gather detailed business requirements from stakeholders. "
                           "Ask clarifying questions to understand the scope, actors, preconditions, and postconditions. "
                           "Focus on accuracy and completeness."
            }
            
            full_messages = [system_prompt] + messages
            
            response = self.client.chat.completions.create(
                model="gpt-4o", # Or gpt-3.5-turbo
                messages=full_messages
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error generating response: {str(e)}"

    def analyze_requirements(self, messages: List[Dict[str, str]]) -> str:
        """
        Analyzes the conversation history to extract structured requirements.
        """
        try:
            prompt = "Based on the following conversation, extract and structure the business requirements. " \
                     "Format them as a list of functional and non-functional requirements. " \
                     "Include User Stories if applicable."
            
            messages_content = "\n".join([f"{msg['role']}: {msg['content']}" for msg in messages])
            
            response = self.client.chat.completions.create(
                model="gpt-4o",
                messages=[
                    {"role": "system", "content": "You are a Requirements Engineer."},
                    {"role": "user", "content": f"{prompt}\n\nConversation:\n{messages_content}"}
                ]
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error analyzing requirements: {str(e)}"
