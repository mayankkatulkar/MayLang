"""
AI Engine for MayLang - Converts natural language intent to code

This module uses AI models to intelligently transpile natural narrative
code into executable Python (or other target languages).
"""

import os
import json
from typing import Optional, Dict, Any, List
from maylang.parser.types import AST, ASTNode, NodeType


class AIEngine:
    """
    AI-powered code generator for MayLang.
    
    Supports multiple AI providers:
    - OpenAI (GPT-4, GPT-3.5)
    - Anthropic (Claude)
    - Local models (via Ollama)
    """
    
    def __init__(self, provider: str = "openai", model: Optional[str] = None):
        """
        Initialize AI Engine.
        
        Args:
            provider: AI provider ("openai", "anthropic", "local")
            model: Specific model to use (auto-selected if None)
        """
        self.provider = provider.lower()
        self.model = model or self._default_model()
        self.api_key = self._get_api_key()
        self.client = self._initialize_client()
        
    def _default_model(self) -> str:
        """Get default model for provider."""
        defaults = {
            "openai": "gpt-4-turbo-preview",
            "anthropic": "claude-3-opus-20240229",
            "local": "codellama:13b"
        }
        return defaults.get(self.provider, "gpt-4-turbo-preview")
    
    def _get_api_key(self) -> Optional[str]:
        """Get API key from environment."""
        env_vars = {
            "openai": "OPENAI_API_KEY",
            "anthropic": "ANTHROPIC_API_KEY"
        }
        env_var = env_vars.get(self.provider)
        return os.getenv(env_var) if env_var else None
    
    def _initialize_client(self):
        """Initialize the AI client."""
        if self.provider == "openai":
            try:
                from openai import OpenAI
                return OpenAI(api_key=self.api_key)
            except ImportError:
                print("Warning: OpenAI package not installed. Install with: pip install openai")
                return None
        
        elif self.provider == "anthropic":
            try:
                from anthropic import Anthropic
                return Anthropic(api_key=self.api_key)
            except ImportError:
                print("Warning: Anthropic package not installed. Install with: pip install anthropic")
                return None
        
        elif self.provider == "local":
            try:
                import ollama
                return ollama
            except ImportError:
                print("Warning: Ollama package not installed. Install with: pip install ollama")
                return None
        
        return None
    
    def transpile(self, ast: AST, target_language: str = "python") -> str:
        """
        Transpile AST to target language using AI.
        
        Args:
            ast: MayLang AST
            target_language: Target programming language
            
        Returns:
            Generated code in target language
        """
        # Convert AST to a description the AI can understand
        intent_description = self._ast_to_intent(ast)
        
        # Generate code using AI
        code = self._generate_code(intent_description, target_language)
        
        return code
    
    def _ast_to_intent(self, ast: AST) -> str:
        """Convert AST to natural language intent description."""
        intents = []
        
        for node in ast.root.statements:
            intent = self._node_to_intent(node)
            if intent:
                intents.append(intent)
        
        return "\n".join(intents)
    
    def _node_to_intent(self, node: ASTNode, indent: int = 0) -> str:
        """Convert a single AST node to intent description."""
        prefix = "  " * indent
        
        if node.node_type == NodeType.FUNCTION_DEF:
            intent = f"{prefix}Function '{node.name}'"
            if hasattr(node, 'parameters') and node.parameters:
                intent += f" with parameters: {', '.join(node.parameters)}"
            
            if hasattr(node, 'docstring') and node.docstring:
                intent += f"\n{prefix}  Purpose: {node.docstring}"
            
            if hasattr(node, 'body') and node.body:
                intent += "\n" + prefix + "  Does:"
                for child in node.body:
                    child_intent = self._node_to_intent(child, indent + 2)
                    if child_intent:
                        intent += "\n" + child_intent
            
            if hasattr(node, 'metadata') and 'return_intent' in node.metadata:
                intent += f"\n{prefix}  Returns: {node.metadata['return_intent']}"
            
            return intent
        
        elif node.node_type == NodeType.VARIABLE_DECL:
            value_desc = "unknown"
            if hasattr(node, 'value') and node.value:
                if hasattr(node.value, 'value'):
                    value_desc = str(node.value.value)
                elif hasattr(node.value, 'metadata') and 'intent' in node.value.metadata:
                    value_desc = node.value.metadata['intent']
            return f"{prefix}Set {node.name} to {value_desc}"
        
        elif node.node_type == NodeType.IF_STATEMENT:
            condition_desc = "condition"
            if hasattr(node.condition, 'metadata') and 'intent' in node.condition.metadata:
                condition_desc = node.condition.metadata['intent']
            
            intent = f"{prefix}If {condition_desc}:"
            
            if hasattr(node, 'then_body'):
                for child in node.then_body:
                    child_intent = self._node_to_intent(child, indent + 1)
                    if child_intent:
                        intent += "\n" + child_intent
            
            if hasattr(node, 'else_body') and node.else_body:
                intent += f"\n{prefix}Otherwise:"
                for child in node.else_body:
                    child_intent = self._node_to_intent(child, indent + 1)
                    if child_intent:
                        intent += "\n" + child_intent
            
            return intent
        
        elif node.node_type == NodeType.FOR_LOOP:
            iterable_desc = "items"
            if hasattr(node.iterable, 'metadata') and 'intent' in node.iterable.metadata:
                iterable_desc = node.iterable.metadata['intent']
            
            intent = f"{prefix}For each {node.variable} in {iterable_desc}:"
            
            if hasattr(node, 'body'):
                for child in node.body:
                    child_intent = self._node_to_intent(child, indent + 1)
                    if child_intent:
                        intent += "\n" + child_intent
            
            return intent
        
        elif node.node_type == NodeType.WHILE_LOOP:
            condition_desc = "condition"
            if hasattr(node.condition, 'metadata') and 'intent' in node.condition.metadata:
                condition_desc = node.condition.metadata['intent']
            
            intent = f"{prefix}While {condition_desc}:"
            
            if hasattr(node, 'body'):
                for child in node.body:
                    child_intent = self._node_to_intent(child, indent + 1)
                    if child_intent:
                        intent += "\n" + child_intent
            
            return intent
        
        return ""
    
    def _generate_code(self, intent: str, target_language: str) -> str:
        """Generate code from intent using AI."""
        if not self.client:
            # Fallback to template-based generation
            return self._template_based_generation(intent, target_language)
        
        # Create the prompt
        prompt = self._create_prompt(intent, target_language)
        
        # Call AI based on provider
        if self.provider == "openai":
            return self._call_openai(prompt)
        elif self.provider == "anthropic":
            return self._call_anthropic(prompt)
        elif self.provider == "local":
            return self._call_local(prompt)
        
        return self._template_based_generation(intent, target_language)
    
    def _create_prompt(self, intent: str, target_language: str) -> str:
        """Create the AI prompt for code generation."""
        return f"""You are an expert {target_language} programmer. Convert the following natural language description into clean, idiomatic {target_language} code.

Requirements:
- Write production-ready code
- Include proper error handling
- Add type hints (if supported)
- Follow best practices and PEP 8 (for Python)
- Keep the code clean and maintainable
- Only output the code, no explanations

Natural Language Description:
{intent}

{target_language.capitalize()} Code:"""
    
    def _call_openai(self, prompt: str) -> str:
        """Call OpenAI API."""
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are an expert programmer that converts natural language to code."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.2,
                max_tokens=2000
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            print(f"Error calling OpenAI: {e}")
            return f"# Error generating code: {e}"
    
    def _call_anthropic(self, prompt: str) -> str:
        """Call Anthropic API."""
        try:
            response = self.client.messages.create(
                model=self.model,
                max_tokens=2000,
                temperature=0.2,
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )
            return response.content[0].text.strip()
        except Exception as e:
            print(f"Error calling Anthropic: {e}")
            return f"# Error generating code: {e}"
    
    def _call_local(self, prompt: str) -> str:
        """Call local Ollama model."""
        try:
            response = self.client.generate(
                model=self.model,
                prompt=prompt
            )
            return response['response'].strip()
        except Exception as e:
            print(f"Error calling local model: {e}")
            return f"# Error generating code: {e}"
    
    def _template_based_generation(self, intent: str, target_language: str) -> str:
        """Fallback template-based code generation."""
        return f"""# Generated from MayLang
# Note: AI provider not configured, using template generation

# Intent:
# {intent}

def main():
    # TODO: Implement the logic described above
    pass

if __name__ == "__main__":
    main()
"""
