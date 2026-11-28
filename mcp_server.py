#import MCP SDK: provides SDKs for building servers and clients in a variety of languages
from mcp.server.fastmcp import FastMCP

#creates an instance of the FastMCP class, which is used to create a server that can handle requests from clients. The server is named "DocumentMCP" and the log level is set to "ERROR", which means that only error messages will be logged.
mcp = FastMCP("DocumentMCP", log_level="ERROR")

#Initialize an empty dictionary to store documents
docs = {
    "deposition.md": "This is a deposition document.",
    "report.pdf": "This is a report document.",
    "financials.docx": "This is a financial document.",
    "outlook.pdf": "This is an outlook document.",
    "plan.md": "This is a plan document.",
    "specs.txt": "This is a specs document."
}

#TODO: write a tool to read a doc
#TODO: write a tool to edit a doc
#TODO: write a tool to return all doc ids
#TODO: write a resource to return the content of a particular doc
#TODO: write a prompt to rewrite a doc in markdown format
#TODO: write a prompt to summarise a doc


if __name__ == "__main__":
    #Start the server and listen for incoming requests using the standard input/output transport mechanism. This allows the server to communicate with clients through the console or terminal.
    mcp.run(transport="stdio")