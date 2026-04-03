import os
import json

class Agent:
    def __init__(self):
        self.setup_tools()
        self.messages = [
            {"role": "system", "content": "You are a helpful assistant."}
        ]
    
    def setup_tools(self):
        self.tools = [
            {
                "type": "function",
                "name": "list_files_in_dir",
                "description": "Lists the files that exist in a given directory (the current directory by default).",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "directory": {
                            "type": "string",
                            "description": "Directory to list (optional). By default, it is the current directory."
                        }
                    },
                    "required": []
                }
            },
        {
                "type": "function",
                "name": "read_file",
                "description": "Reads the contents of a file at a specified path.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "path": {
                            "type": "string",
                            "description": "The path of the file to read."
                        }
                    },
                    "required": ["path"]
                }
            },
            {
                "type": "function",
                "name": "edit_file",
                "description": "Edits the contents of a file by replacing prev_text with new_text. Creates the file if it doesn't exist.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "path": {
                            "type": "string",
                            "description": "The path of the file to edit."
                        },
                        "prev_text": {
                            "type": "string",
                            "description": "The text to search for and replace (can be empty for new files)"
                        },
                        "new_text": {
                            "type": "string",
                            "description": "The text that will replace prev_text (or the text for a new file)"
                        }
                    },
                    "required": ["path", "new_text"]
                }
            }            
        ]
        
    #Definition of Tools
    def list_files_in_dir(self, directory="."):
        print("=====> Tool called: list_files_in_dir")
        try:
            files = os.listdir(directory)
            return {"files": files}
        except Exception as e:
            return {"error": str(e)}
        
    #Tool: Read files
    def read_file(self, path):
        print("=====> Tool called: read_file")
        try:
            with open(path, encoding="utf-8") as f:
                return f.read()
        except Exception as e:
            err = f"Error reading file {path}"
            print(err)
            return err
        
    #Tool: Edit files
    def edit_file(self, path, prev_text, new_text):
        print("=====> Tool called: edit_file")
        try:
            existed = os.path.exists(path)
            if existed and prev_text:
                content = self.read_file(path)
                
                if prev_text not in content:
                    return f"Text {prev_text} not found in the file"
                
                content = content.replace(prev_text, new_text)
                
            else:
                #Create or overwrite directly with the new text.
                dir_name = os.path.dirname(path)
                if dir_name:
                    os.makedirs(dir_name, exist_ok=True)
                
                content = new_text
                
            with open(path, "w", encoding="utf-8") as f:
                f.write(content)
                
            action = "edited" if existed and prev_text else "created"
            return f"File {path} {action} successfully"
        except Exception as e:
            err = f"Error creating or editing file {path}"
            print(err)
            return err



    #Processing the response of the model, calling the tools if needed and adding the output to the memory.
    def process_response(self, response):
        
        self.messages += response.output
        
        for output in response.output:
            if output.type == "function_call":
                fn_name = output.name
                args = json.loads(output.arguments)
                
                print(f"  - The model considers calling the tool {fn_name}")
                print(f"  - Arguments: {args}")
                
                if fn_name == "list_files_in_dir":
                    result = self.list_files_in_dir(**args)
                elif fn_name == "read_file":
                    result = self.read_file(**args)
                elif fn_name == "edit_file":
                    result = self.edit_file(**args)
                    
                #Add to memory the response of the call
                self.messages.append({
                    "type": "function_call_output",
                    "call_id": output.call_id,
                    "output": json.dumps({
                        "files": result
                    })
                })
                    
                return True
                
            elif output.type == "message":
                reply = "\n".join(part.text for part in output.content)
                print(f"Assistant: {reply}")
                
        return False