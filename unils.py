# 修正导入路径
from langchain_core.prompts import ChatPromptTemplate
from prompt_template import system_template_text, user_template_text
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import PydanticOutputParser
from xiaohongshu_model import Xiaohongshu

# 修正变量名错误 them → theme
def generate_xiaohongshu(theme, openai_api_key):
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_template_text),
        ("user", user_template_text)
    ])
    model = ChatOpenAI(model="glm-4", api_key=openai_api_key, base_url="https://open.bigmodel.cn/api/paas/v4/")
    # 修正变量名 output_parsers → output_parser
    output_parser = PydanticOutputParser(pydantic_object=Xiaohongshu)
    chain = prompt | model | output_parser
    result = chain.invoke({
        "parser_instructions": output_parser.get_format_instructions(),
        "theme": theme
    })
    return result
