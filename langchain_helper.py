from langchain_ollama import OllamaLLM
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain.chains import SequentialChain

def generate_restraunt_name_and_items(cuisine):
                
    llm = OllamaLLM(model = "phi3", temperature=0.6)

    prompt_template_name = PromptTemplate(

        input_variables = ['cuisine'],
        template = "I want to open a {cuisine} food restaurant. Suggest a fancy name."
    )

    name_chain = LLMChain(llm = llm, prompt = prompt_template_name, output_key="restaurant_name")

    prompt_template_items = PromptTemplate(

        input_variables = ['restaurant_name'],
        template = "Suggest me menu items for {restaurant_name}. Seperate the items with commas"
    )

    food_item_chain = LLMChain(llm = llm, prompt = prompt_template_items, output_key="menu_items")

    chain = SequentialChain(
        chains = [name_chain, food_item_chain],
        input_variables = ['cuisine'],
        output_variables = ['restaurant_name', 'menu_items']
    )

    response = chain({'cuisine': cuisine})

    return response

if __name__ == "__main__":
    print(generate_restraunt_name_and_items("Italian"))