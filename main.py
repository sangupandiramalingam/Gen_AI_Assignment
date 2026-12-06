from pathlib import Path
from dotenv import load_dotenv
from google.genai import types
from google.genai import errors
from google import genai
import os 
import time
import json

MODEL_NAME = "gemini-3.8-flash"
TEMPERATURE = 0.0
load_dotenv()  
api_key=os.getenv("GEMINI_API_KEY")
print("API KEY LOADED :",bool(api_key)) 
client = genai.Client(api_key=api_key)

print("Gemini client created successfully")

# for model in client.models.list():
#     print(model.name)


file_path_a = Path("E:/Gen_AI_Assignment/Abstracts/Pair_1_PaperA_Abs.txt")
file_path_b = Path("E:/Gen_AI_Assignment/Abstracts/Pair_1_PaperB_Abs.txt")
abstract_a = file_path_a.read_text(encoding="utf-8")
abstract_b =file_path_b.read_text(encoding="utf-8") 

#print(abstract_a)
#print(abstract_b)

Prompt_path=Path("E:/Gen_AI_Assignment/Prompts/Structured.txt")

template=Prompt_path.read_text(encoding="utf-8")  

prompt=template.replace("{abstract_a}", abstract_a)
prompt=prompt.replace("{abstract_b}",abstract_b)

#print(prompt) 

def load_abstracts(pair_number):
    file_path_a = Path(f"E:/Gen_AI_Assignment/Abstracts/Pair_{pair_number}_PaperA_Abs.txt")
    file_path_b = Path(f"E:/Gen_AI_Assignment/Abstracts/Pair_{pair_number}_PaperB_Abs.txt")
    abstract_a = file_path_a.read_text(encoding="utf-8")
    abstract_b = file_path_b.read_text(encoding="utf-8") 
    return abstract_a, abstract_b    


def generate_prompt(pair_number, strategy):
    abstract_a, abstract_b = load_abstracts(pair_number)

    prompt_path = Path(f"E:/Gen_AI_Assignment/Prompts/{strategy}.txt")

    template = prompt_path.read_text(encoding="utf-8")

    prompt = template.replace("{abstract_a}", abstract_a)
    prompt = prompt.replace("{abstract_b}", abstract_b)

    return prompt

def generate_prediction(prompt):
#  print("Sending request to Gemini...", flush=True)
 for attempt in range(3):
        try:
            print(f"Sending request - Attempt {attempt + 1}")
            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt,
                config=types.GenerateContentConfig(
                    temperature=TEMPERATURE
                )
            )
            print("Response received successfully")
            break
        except errors.ServerError as e:
            if e.code != 503 or attempt == 2:
                raise
            print("Server unavailable. Retrying in 10 seconds...")
            time.sleep(10)
#  print("Response received successfully", flush=True)
 response_text = response.text

 cleaned_response = response_text.replace("```json", "")
 cleaned_response = cleaned_response.replace("```", "")
 cleaned_response = cleaned_response.strip()

# make sure the cleaned_response is a valid JSON string
 prediction = json.loads(cleaned_response)
# validation of required fields in the prediction
 required_fields = ["conflicting_claim", "conflict_type", "explanation"]
 for field in required_fields:
    if field in prediction:
        print(field,": Present")
    else:
        raise ValueError(f"Missing required field: {field}")
    #Validation of conflict_type against Unknown 
 valid_conflict_types = [
    "contradictory_results",
    "methodological_disagreement",
    "replication_failure",
    "definition_scope_mismatch",
    "effect_size_disagreement",
    "outdated_information"
]

 if prediction["conflict_type"] not in valid_conflict_types:
    raise ValueError("Invalid conflict type")

 print("Conflict type validation successful")
 return prediction

# print(type(cleaned_response))
# print(type(prediction))

# print("Conflict type:", prediction["conflict_type"])

# print(prompt)

# for pair_number in [1, 2, 3]:
#     for strategy in ["Zeroshot", "Structured"]:

#         prompt = generate_prompt(pair_number, strategy)

#         print(f"\nPair {pair_number} - {strategy}")
#         print(prompt)
#         # print("=" * 60)



def save_prediction_to_json(prediction, pair_number,strategy):
   
 output_path=Path(f"outputs/pair_{pair_number}_{strategy}.json")
 with open(output_path,"w",encoding="utf-8") as file:
  json.dump(prediction,file,indent=4,ensure_ascii=False)
 print(f"Prediction saved: {output_path}")


 
# Writing the prediction to a JSON file
for pair_number in [1,2,3]:
        for strategy in ["Zeroshot", "Structured"]:
           prompt = generate_prompt(pair_number, strategy)
           prediction=generate_prediction(prompt)
#print("Prediction:", prediction)
           save_prediction_to_json(prediction, pair_number, strategy) 
           print("="*60)
print("\nAll six experiments completed successfully!")
