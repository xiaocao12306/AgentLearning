from typing import Dict,Any
from search import search
class ToolExecutor:
	def __init__(self):
		self.tools:Dict[str,Dict[str,Any]] = {}

	def registerTool(self,name:str,func:callable,description:str):
		if name in self.tools:
			raise ValueError(f"工具 '{name}' 已经注册，不能重复注册。")
		self.tools[name] = {
			"description": description,
			"func":func}
		print(f"🛠️ 工具 '{name}' 注册成功。")
	
	def getTool(self,name:str) -> Dict[str,Any]:
		tool = self.tools.get(name,{}).get("func",None)
		if not tool:
			raise ValueError(f"工具 '{name}' 未注册，请检查工具名称。")
		return tool
	
	def getAvailableTools(self) -> str:
		tool_descriptions = [
			f"{name}: {info['description']}"
			for name, info in self.tools.items()
		]
		return "\n".join(tool_descriptions)
	
if __name__ == '__main__':
	toolExecutor = ToolExecutor()
	search_description = "一个网页搜索引擎。当你需要回答关于时事、事实以及在你的知识库中找不到的信息时，应使用此工具。"
	
	toolExecutor.registerTool("Search",search,search_description)

	print("\n--- 可用工具列表 ---")
	print(toolExecutor.getAvailableTools())
	print("\n --- 执行 Action：Search['英伟达最新的 GPU 型号是什么？'] ---")

	tool_name = "Search"
	tool_input = "英伟达最新的 GPU 型号是什么？"

	tool_function = toolExecutor.getTool(tool_name)

	if tool_function:
		observation = tool_function(tool_input)
		print(f"--- 观察（Observation）结果 ---\n{observation}")
	else:
		print(f"工具 '{tool_name}' 未找到，无法执行。")