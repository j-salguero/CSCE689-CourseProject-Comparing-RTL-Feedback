from openai import OpenAI
import os

def read_LLM_summary_prompt(LLM_written_prompt):
	"""Read and save the provided LLM-generated feedback summary prompt"""
	
	# open txt file and save into variable
	with open(LLM_written_prompt, "r", encoding = "utf-8") as LLM_prompt_file:
		
		# this should read in the entire file at once
		LLM_prompt = LLM_prompt_file.read()

	# return the full written prompt as a string
	return LLM_prompt

def add_raw_feedback_to_LLM_prompt(LLM_prompt, raw_feedback):
	"""After reading in the LLM prompt, need to add the raw_feedback at the end of the prompt
	   so all of the information can be fed to the LLM at once"""
	
	# raw_feedback input should already be saved as a string
	# just need to concat the raw_feedback to LLM_prompt
	LLM_prompt_plus_raw_feedback = LLM_prompt + raw_feedback

	# return the full written prompt as a string
	return LLM_prompt_plus_raw_feedback

def generate_LLM_feedback_summary(LLM_prompt_plus_raw_feedback):
	"""Use the update prompt containing the raw feedback to generate LLM feeback summary """
	
	# using OpenAI to access an LLM
	# using TAMU's AP
	# create client
	client = OpenAI(api_key = os.environ["TAMU_API_KEY"], base_url = "https://chat-api.tamu.ai/openai")
	
	# send the updated prompt to LLM
	response = client.chat.completions.create(model = "protected.gpt-4.1-mini", messages = [{"role": "user", "content": LLM_prompt_plus_raw_feedback}], stream = True)
	
	# save the results
	LLM_generated_feedback_summary = ""
	for i in response:
		if i.choices and i.choices[0].delta.content:
			LLM_generated_feedback_summary += i.choices[0].delta.content

	# return the results
	return LLM_generated_feedback_summary

def save_LLM_generated_feedback_summary(LLM_generated_feedback_summary, output_file_path):
	"""Save the LLM-generated feedback summary into a text file"""

	# save the feedback summary into a new file
	with open(output_file_path, "w") as output_file:
		output_file.write(LLM_generated_feedback_summary)
