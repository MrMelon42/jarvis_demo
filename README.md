This is a proof-of-concept for an AI assistant I'm building. It doesn't have a memory system and I will probably change the vision model to 
a smaller one. Currently it uses Llama 3.2 3B Instruct and 11B Vision Instruct. It's built to run on MacOS right now. I haven't tested
it on other systems. 

If you want to run the program, download this repository and in terminal navigate to the folder of the project using ```cd``` commands
then create a virtual environment with these commands: <br>
CREATE VENV: ```python3 -m venv .venv```<br>
START VENV: ```source .venv/bin/activate```<br>
START MODEL: ```python main.py``` <br>
END VENV: ```deactivate``` <br>

The model folders have been excluded from this repo to save space, they must be downloaded from my hugging face repositories under the 
Llama 3.2 license. To do this, download each model from these links and place them into the models folder: <br>
3B Instruct: https://huggingface.co/MrMelon42/llama-3.2-3b-instruct-4bit-mlx/tree/main <br>
11B Vision Instruct: https://huggingface.co/MrMelon42/llama-3.2-11b-vision-instruct-4bit
