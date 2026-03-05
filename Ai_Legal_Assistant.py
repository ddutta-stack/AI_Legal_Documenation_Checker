import requests
import gradio as gr
Ollama_URL = "http://localhost:11434/api/v1/generate"
Legal_template={
    """ 
        You are a legal assistant. Your task is to analyze the provided legal document and identify any potential issues or areas of concern. Please review the document carefully and provide a detailed report highlighting any legal risks, ambiguities, or inconsistencies that may be present. Your analysis should be thorough and comprehensive, covering all relevant aspects of the document. Please ensure that your report is clear, concise, and well-organized, making it easy for the user to understand the identified issues and their implications.
    """
}

def analyze_legal_document(document):
    prompt = Legal_template + "\n\n" + document
    response = requests.post(Ollama_URL, json={"model": "legal-assistant", "prompt": prompt})
    if response.status_code == 200:
        return response.json().get("text", "No analysis provided.")
    else:
        return f"Error: {response.status_code} - {response.text}"