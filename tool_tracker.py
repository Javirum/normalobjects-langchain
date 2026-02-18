from langchain_core.callbacks import BaseCallbackHandler
from tools import consult_demogorgon, check_hawkins_records, cast_interdimensional_spell, gather_party_wisdom, tools

class ToolUsageTracker(BaseCallbackHandler):
    """Track tool usage for analysis"""
    def __init__(self):
        self.usage_count = {tool.name: 0 for tool in tools}
        self.tool_sequences = []
        self.solutions = []
        self._current_input = None
        self.prompt_tokens = 0
        self.completion_tokens = 0
        self.total_tokens = 0
        self.llm_calls = 0

    def on_chain_start(self, serialized, inputs, **kwargs):
        """Capture the complaint input when the chain starts"""
        if "input" in inputs:
            self._current_input = inputs["input"]

    def on_chain_end(self, outputs, **kwargs):
        """Called automatically when the agent finishes a response"""
        if "output" in outputs and self._current_input:
            self.solutions.append({
                "complaint": self._current_input,
                "solution": outputs["output"],
            })
            self._current_input = None

    def on_llm_end(self, response, **kwargs):
        """Track token usage after each LLM call"""
        self.llm_calls += 1
        if response.llm_output:
            usage = response.llm_output.get("token_usage", {})
            self.prompt_tokens += usage.get("prompt_tokens", 0)
            self.completion_tokens += usage.get("completion_tokens", 0)
            self.total_tokens += usage.get("total_tokens", 0)

    def on_tool_start(self, serialized, input_str, **kwargs):
        """Called automatically when a tool starts running"""
        tool_name = serialized.get("name", "")
        self.track_usage(tool_name)

    def track_usage(self, tool_name: str):
        """Track when a tool is used"""
        if tool_name in self.usage_count:
            self.usage_count[tool_name] += 1
            self.tool_sequences.append(tool_name)

    def get_statistics(self):
        """Get usage statistics"""
        return {
            "total_tool_calls": sum(self.usage_count.values()),
            "tool_counts": self.usage_count,
            "most_used": max(self.usage_count.items(), key=lambda x: x[1])[0] if self.usage_count else None,
            "tool_sequences": self.tool_sequences,
            "solutions": self.solutions,
        }

# Example: Analyze tool usage
tracker = ToolUsageTracker()

# After running complaints, analyze
print("\n=== Tool Usage Analysis ===")
stats = tracker.get_statistics()
print(f"Total tool calls: {stats['total_tool_calls']}")
print(f"Tool usage counts: {stats['tool_counts']}")
print(f"Most used tool: {stats['most_used']}")
print(f"\nTool sequence examples:")
for i in range(min(3, len(stats['tool_sequences']))):
    print(f"  Sequence {i+1}: {' -> '.join(stats['tool_sequences'][i:i+3])}")
