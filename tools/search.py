from serpapi import SerpApiClient
import os
from dotenv import load_dotenv
load_dotenv(override=True)
def search(query: str) -> list:

	print(f"🔍 正在使用 SerpAPI 搜索：{query} ...")

	try:
		api_key = os.getenv("SERPAPI_API_KEY")
		if not api_key:
			raise ValueError("SERPAPI_API_KEY 环境变量未设置，请检查配置。")
		
		params = {
			"engine": "google",
			"q": query,
			"api_key": api_key,
			"gl":"cn",
			"hl":"zh-cn"
		}

		client = SerpApiClient(params)
		results = client.get_dict()
		print(f"✅ SerpAPI 调用成功，处理结果...")
		# print(results)

		if "answer_box_list" in results:
			return "\n".join(results["answer_box_list"])
		if "answer_box" in results:
			return results["answer_box"]["answer"]
		if "knowledge_graph" in results and "description" in results["knowledge_graph"]:
			return results["knowledge_graph"]["description"]
		if "organic_results" in results and results["organic_results"]:
			snippets  = [
				f"[{i+1}]{res.get('title','')}\n{res.get('snippet','')}"
				for i, res in enumerate(results["organic_results"][:3])
			]
			return "\n\n".join(snippets)
		
		return f"对不起，未找到关于 '{query}' 的相关信息。"
	except Exception as e:
		return f"❌ SerpAPI 调用失败：{str(e)}"