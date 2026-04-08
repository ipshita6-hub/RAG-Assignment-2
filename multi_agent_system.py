from typing import TypedDict
from langgraph.graph import StateGraph

class State(TypedDict):
    input: str
    ingredients: str
    recipe: str
    tips: str
    final_output: str


def extract_ingredients(state: State):
    ingredients = f"Extracted ingredients from: {state['input']}"
    return {"ingredients": ingredients}


def generate_recipe(state: State):
    recipe = """
    Step 1: Chop vegetables
    Step 2: Heat oil and sauté onions
    Step 3: Add tomatoes and cook
    Step 4: Add pasta and mix well
    """
    return {"recipe": recipe}


def cooking_tips(state: State):
    tips = """
    - Add spices for better taste
    - Cook on medium flame
    - Garnish before serving
    """
    return {"tips": tips}


def finalize_recipe(state: State):
    final_output = f"""
    RECIPE:

    {state['recipe']}

    TIPS:
    {state['tips']}
    """
    return {"final_output": final_output}


def main():
    user_input = input("Enter ingredients: ")

    state = {"input": user_input}

    graph = StateGraph(State)

    graph.add_node("ingredients", extract_ingredients)
    graph.add_node("recipe", generate_recipe)
    graph.add_node("tips", cooking_tips)
    graph.add_node("final", finalize_recipe)

    graph.set_entry_point("ingredients")

    graph.add_edge("ingredients", "recipe")
    graph.add_edge("recipe", "tips")
    graph.add_edge("tips", "final")

    app = graph.compile()

    result = app.invoke(state)

    print("\nFINAL OUTPUT:\n")
    print(result["final_output"])


if __name__ == "__main__":
    main()