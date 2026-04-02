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
                "description": "Lista los archivos que existen en un directorio dado (por defecto es el directorio actual)",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "directory": {
                            "type": "string",
                            "description": "Directorio para listar (opcional). Por defecto es el directorio actual"
                        }
                    },
                    "required": []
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