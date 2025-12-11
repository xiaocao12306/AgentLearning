from dotenv import load_dotenv
import os
from openai import OpenAI
from typing import List,Dict
load_dotenv(override=True)

class HelloAgentsLLM:

	def __init__(self,model:str = None,apiKey:str=None,baseUrl:str=None,timeout:int=None):
		self.model = model or os.getenv("LLM_MODEL_ID")
		self.apiKey = apiKey or os.getenv("LLM_API_KEY")
		self.baseUrl = baseUrl or os.getenv("LLM_BASE_URL")
		self.timeout = timeout or int(os.getenv("LLM_TIMEOUT",60))

		if not all([self.model,self.apiKey,self.baseUrl]):
			raise ValueError("模型 ID、API Key 和 Base URL 都不能为空，请检查环境变量配置。")
		print(f"🚀 初始化 LLM 客户端，模型：{model}，Base URL：{self.baseUrl}")
		self.client = OpenAI(api_key=self.apiKey,base_url=self.baseUrl,timeout=self.timeout,default_headers={})
	def think(self,message: List[Dict[str,str]],temperature: float = 0) -> str:
			print(f"🤔 正在调研 {self.model} ...")

			try:
				response = self.client.chat.completions.create(
					model=self.model,
					messages=message,
					temperature=temperature,
					stream=True
				)
				print("✅ 大语言模型调用成功：")
				collected_content = []
				for chunk in response:
					content= chunk.choices[0].delta.content or ""
					print(content, end="", flush=True)
					collected_content.append(content)
				print()
				return "".join(collected_content)
			
			except Exception as e:
				print("❌ 大语言模型调用失败：", str(e))
				return None


if __name__ == '__main__':
    try:
        llmClient = HelloAgentsLLM()
        
        exampleMessages = [
            {"role": "system", "content": "You are a helpful assistant that writes Python code."},
            {"role": "user", "content": "写一个快速排序算法"}
        ]
        
        print("--- 调用LLM ---")
        responseText = llmClient.think(exampleMessages)
        if responseText:
            print("\n\n--- 完整模型响应 ---")
            print(responseText)

    except ValueError as e:
        print(e)