Project Overview
This project is an AI-powered application that transforms pet photographs into Renaissance-style oil paintings. The system uses OpenAI's artificial intelligence models to analyze pet images and generate artistic portraits.

Technologies and Libraries Used
Programming Language
Python - The core programming language used to build the application
Libraries and Dependencies
OpenAI Python SDK (openai>=1.40.0) - Official library to communicate with OpenAI's AI models
python-dotenv (>=1.0) - Loads API keys and configuration from environment files
Pillow (>=10.0) - Python Imaging Library for image processing
AI Models Used
Model Name	Type	Purpose in Project
GPT-4.1-mini	Vision Language Model	Analyzes pet photographs to extract attributes like species, coat color, eye color, and markings
GPT-Image-1	Image Generation Model	Generates Renaissance-style oil paintings based on the original photo and text prompt
System Architecture
The application follows a modular architecture with six Python modules:

cli.py - Command Line Interface module that handles user input
config.py - Configuration module storing art styles and prompt settings
vision.py - Vision module that interfaces with GPT-4 Vision API
prompt.py - Prompt Builder module that constructs generation instructions
generate.py - Image Generation module that interfaces with GPT-Image API
experiment.py - Experiment Runner module that orchestrates the workflow
Detailed Workflow
Phase 1: Input Processing
The user provides a pet photograph either as a single image or a directory of images. The command line interface (cli.py) parses the user's arguments including the desired art style and prompt budget.

Phase 2: Pet Attribute Extraction
The vision module (vision.py) performs the following operations:

Reads the pet photograph from disk
Converts the image to Base64 encoding format
Sends the encoded image to the GPT-4.1-mini Vision Model
The model analyzes the image and returns a JSON response containing:
Species (dog, cat, etc.)
Coat colors
Eye color
Distinctive markings
Phase 3: Prompt Construction
The prompt builder module (prompt.py) assembles the final generation prompt by combining:

Base instruction: "Create a Renaissance oil portrait from this pet photo"
Style description: Retrieved from config.py based on user selection
Composition guidelines: Portrait framing and positioning
Pet attributes: Species, coat, eyes, and markings from Phase 2
Identity preservation instructions: Ensures the AI maintains the pet's recognizable features
Negative prompts: Instructions to avoid common generation errors
Budget instruction: Controls prompt verbosity
Phase 4: Image Generation
The generation module (generate.py) performs the following:

Opens the original pet photograph
Sends the image and constructed prompt to the GPT-Image-1 Model
The model generates a 1024x1024 pixel Renaissance-style portrait
Receives the generated image as Base64 encoded data
Decodes and saves the image as a PNG file
Phase 5: Result Storage
The experiment module (experiment.py) records all experiment data including:

Input and output file paths
Style and budget settings used
Complete prompt text
Prompt character and token counts
Generation time       
AI Models - Detailed Description
Model 1: GPT-4.1-mini (Vision)
Purpose: Image understanding and attribute extraction

How it is used: This model receives the pet photograph and a structured prompt asking it to identify the pet's physical characteristics. The model processes the visual information and returns a JSON-formatted response containing the extracted attributes.

API Endpoint: chat.completions.create() with image content

Model 2: GPT-Image-1 (Image Generation)
Purpose: Artistic image generation

How it is used: This model receives both the original pet photograph and the text prompt describing the desired Renaissance portrait style. It uses the original image as a reference to maintain the pet's identity while transforming the visual style to match classical oil painting techniques.

API Endpoint: images.edit() with image and prompt

Available Art Styles
Dutch Chiaroscuro - Inspired by 17th century Dutch Golden Age paintings with dramatic lighting and dark backgrounds
High Renaissance - Inspired by Italian Renaissance masters with soft daylight and balanced compositions
Northern Renaissance - Inspired by Flemish painters with meticulous detail and crisp edges
Conclusion
This project demonstrates the integration of multiple AI models in a pipeline architecture. The GPT-4.1-mini vision model provides intelligent image analysis, while the GPT-Image-1 model performs the creative transformation. The modular design allows for easy experimentation with different prompting strategies and art styles.
