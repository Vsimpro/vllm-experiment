import os, argparse

from pathlib import Path

from src.git_cloner     import clone_directory as git_clone
from src.prompt_builder import render_prompt

from src.api import vllm_api

#
#   Helpers
#
def read_file( path : str) -> str:
    with open( path, "r") as f:
        return f.read()


def dirwalk( path : str, filetype : str = "" ):
    filenames = []
    for root, _, files in os.walk( path ):
        for name in files:
            full_path = os.path.join(root, name)
            
            if not full_path.endswith( filetype ) and filetype != "":
                continue

            print( full_path )
            filenames.append( full_path )
    
    return filenames


#
#   Entrypoint
#
def main( repository_link : str, language : str, filetype : str = "" ):
    
    # Cache git repo to test.
    repository_path = git_clone(repository_link)

    # Iterate wanted files
    files_to_check = dirwalk( repository_path, filetype )
    for file in files_to_check:
        
        # Build prompt with code to be tested.
        prompt = render_prompt(
            "./prompts/tweaked.jinja2",
            code_snippet = read_file( file ),
            language     = filetype,
        )

        print("\n" + prompt + "\n")
        # Poll the HF "test model" API for a result. 
        # TODO: Validate that the prompt works. 
        result = vllm_api( prompt, language )
        
        # No Vulnerability, skip this result.
        if "No Vulnerability".lower() in result.lower():
            continue 
        
        # If vulnerability is detected, write the results down.
        with open("results/result_" + file.split("/")[-1] + ".txt", "a+") as f:
            f.write(f"{file} result\n")
            f.write(result)
        
    
if __name__ == "__main__":
    
    # Ensure required paths are present
    Path("cache").mkdir(parents=True, exist_ok=True)
    Path("results").mkdir(parents=True, exist_ok=True)
    
    parser = argparse.ArgumentParser(
        description="Fetch a repository from a provided git link."
    )

    # Required
    parser.add_argument(
        "repository",
        help = "The git repository link to be cloned (required)"
    )
    
    # Required
    parser.add_argument(
        "language",
        help = "The language for the code. Availabe: 'python', 'javascript', 'typescript', 'java', 'c', 'cpp', 'csharp', 'go', 'rust', 'php', 'ruby', 'swift', 'kotlin'. "
    )

    # optionals
    parser.add_argument(
        "-f", "--filetype",
        help    = "If selected, only check for files with this extension. eg '.py', '.cpp' ",
        default = None
    )

    args = parser.parse_args()
    main(args.repository, args.language, args.filetype)