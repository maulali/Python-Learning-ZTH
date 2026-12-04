import json
from pathlib import Path
from typing import TypedDict
from langgraph.graph import StateGraph,START,END
from langchain_groq import ChatGroq
from tools.bike_data_provider import fetch_bikes
from tools.bike_data_provider import fetch_bikes, normalize_bikes
from dotenv import load_dotenv

load_dotenv()


model = ChatGroq(model="openai/gpt-oss-20b")


BASE_DIR = Path(__file__).resolve().parent

DATA_FILE = BASE_DIR / "data" / "bikes.json"

class BikeState(TypedDict):

    budget: int
    category: str
    condition: str
    mileage: int
    city: str
    bikes: list
    filtered_bikes: list
    recommended_bikes: list
    result: str

initial_state: BikeState = {

    "budget": 355600,
    "category": "All Categories",
    "condition": "Both",
    "mileage": 55,
    "city": "Pune",
    "bikes": [],
    "filtered_bikes": [],
    "recommended_bikes": [],
    "result": ""
}



def load_bike_data(state: BikeState):

    print("\nFetching live bike data...")

    try:
        bikes = fetch_bikes()

        print(f"Live bikes received: {len(bikes)}")

        return {"bikes": bikes}

    except (ValueError, Exception) as error:

        print(f"Bike data error: {error}")

        return {"bikes": []}


def filter_bike_node(state: BikeState):

    filtered_bikes = []

    for bike in state["bikes"]:
        
        price = bike["price"]

        if isinstance(price, str):

            price = (
                price.replace("₹", "")
                     .replace(",", "")
                     .strip()
            )

            price = int(price)

        if price > state["budget"]:
            continue

        if state["category"] != "All Categories":

            if bike["category"] != state["category"]:
                continue

        if state["condition"] != "Both":

            if bike["condition"] != state["condition"]:
                continue

        filtered_bikes.append(bike)

    print(f"\nMatching bikes found: {len(filtered_bikes)}")

    return {
        "filtered_bikes": filtered_bikes
    }

def check_bike_availability(state:BikeState):
    
    bikes = state['filtered_bikes']
    
    if len(bikes) > 0:
        return "bikes_found"
    
    else:
        return "no_bikes"
 
 

# ==========================================
# STAGE 10: BIKE SCORING NODE
# ==========================================

def bike_scoring_node(state: BikeState):

    scored_bikes = []

    for bike in state["filtered_bikes"]:

        score = 0

        # 1. Budget Score (40 points)
        price = bike["price"]

        if isinstance(price, str):
            price = int(
                price.replace("₹", "").replace(",", "").strip()
            )

        budget = state["budget"]

        if budget > 0:

            budget_usage = price / budget

            if budget_usage <= 0.70:
                score += 40

            elif budget_usage <= 0.85:
                score += 35

            elif budget_usage <= 0.95:
                score += 30

            else:
                score += 20

        # 2. Mileage Score (30 points)
        mileage = bike.get("mileage", 0)
        required_mileage = state["mileage"]

        if mileage >= required_mileage:
            score += 30

        elif mileage >= required_mileage * 0.80:
            score += 20

        elif mileage > 0:
            score += 10

        # 3. Engine Suitability Score (20 points)
        engine_cc = bike.get("engine_cc", 0)

        if 250 <= engine_cc <= 500:
            score += 20

        elif engine_cc > 0:
            score += 10

        # 4. Condition Score (10 points)
        condition = bike.get("condition", "")

        if condition == "New":
            score += 10

        elif condition == "Used":
            score += 7

        # Store score
        bike["score"] = score

        scored_bikes.append(bike)

    # Highest score first
    scored_bikes.sort(
        key=lambda bike: bike["score"],
        reverse=True
    )

    print("\nBike scoring completed!")

    return {
        "recommended_bikes": scored_bikes
    }
 

# ==========================================
# STAGE 11: AI RECOMMENDATION NODE
# ==========================================

def recommendation_node(state: BikeState):

    bikes = state["recommended_bikes"]

    if not bikes:
        return {
            "result": "No matching bikes found."
        }

    top_bikes = bikes[:5]

    result = []

    result.append("BIKE BUYING RECOMMENDATIONS")
    result.append("=" * 40)

    for index, bike in enumerate(top_bikes, start=1):

        result.append(f"\nRank: {index}")
        result.append(f"Bike: {bike['name']}")
        result.append(f"Brand: {bike['brand']}")
        result.append(f"Price: ₹{bike['price']}")
        result.append(f"Mileage: {bike['mileage']} kmpl")
        result.append(f"Engine: {bike['engine_cc']} CC")
        result.append(f"Condition: {bike['condition']}")
        result.append(f"Score: {bike['score']}/100")

        if bike["mileage"] < state["mileage"]:
            result.append("Mileage: Below your preference")
        else:
            result.append("Mileage: Meets your preference")

        result.append("-" * 40)

    result.append("\nBEST MATCH")
    result.append(f"{top_bikes[0]['name']} is your highest-scoring bike.")

    return {
        "result": "\n".join(result)
    }


def no_bikes_node(state: BikeState):

    print("\nSorry! No matching bikes found.")

    return {
        "recommended_bikes": [],
        "result": "No bikes found. Please increase your budget or change filters."
    }




# print("\n========== BIKE BUYING PLANNER ==========")

# loaded_result = load_bike_data(initial_state)

# state = {**initial_state,**loaded_result}

# filtered_result = filter_bike_node(state)

# state.update(filtered_result)


# print("\n========== FILTERED BIKE LIST ==========")

# if state["filtered_bikes"]:

#     for bike in state["filtered_bikes"]:

#         print("\nBike Name:", bike["name"])
#         print("Brand:", bike["brand"])
#         print("Category:", bike["category"])
#         print("Price: ₹", bike["price"])
#         print("Condition:", bike["condition"])
#         print("-----------------------------")

# else:

#     print("No matching bikes found!")
    
    

# ==========================================
# LANGGRAPH WORKFLOW
# ==========================================

graph = StateGraph(BikeState)

# Register nodes
graph.add_node("load_bikes", load_bike_data)
graph.add_node("filter_bikes", filter_bike_node)
graph.add_node("bike_scoring", bike_scoring_node)
graph.add_node("recommendation", recommendation_node)
graph.add_node("no_bikes", no_bikes_node)

# Connect nodes
graph.add_edge(START, "load_bikes")
graph.add_edge("load_bikes", "filter_bikes")

# Conditional routing
graph.add_conditional_edges(
    "filter_bikes",
    check_bike_availability,
    {
        "bikes_found": "bike_scoring",
        "no_bikes": "no_bikes"
    }
)

graph.add_edge("bike_scoring", "recommendation")
graph.add_edge("recommendation", END)
graph.add_edge("no_bikes", END)

# Compile graph
app = graph.compile()


# ==========================================
# EXECUTE WORKFLOW
# ==========================================

print("\n========== BIKE BUYING PLANNER ==========")

result = app.invoke(initial_state)


# ==========================================
# DISPLAY FINAL RESULT
# ==========================================

print("\n========== TOP BIKE RECOMMENDATIONS ==========")

print(result["result"])

for bike in result["recommended_bikes"]:

    print("\nBike:", bike["name"])
    print("Brand:", bike["brand"])
    print("Price:", bike["price"])
    print("Mileage:", bike["mileage"])
    print("Score:", bike["score"], "/ 100")

    print("--------------------------------")

print("\n========== PROCESS COMPLETED ==========")
