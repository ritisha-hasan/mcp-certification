from dataclasses import Field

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

#TODO: write a tool to read doc content
@mcp.tool(
    name="read_doc_content",
    description="Read the content of a document by its ID and return it as a string."
)
def read_doc_content(
    doc_id: str = Field(description="The ID of the document to read.")
):
    if doc_id not in docs:
        raise ValueError(f"Document with ID '{doc_id}' not found.")

    #else, return the content of the document
    return docs[doc_id]


#TODO: write a tool to edit a doc
@mcp.tool(
    name="edit_doc_content",
    description="Edit the content of a document by replacing a string in the document's content with a new string."
)
def edit_doc_content(
    doc_id: str = Field(description="The ID of the document that is going to be edited."),
    old_content: str = Field(description="The content to be replaced in the document, including whitespace and punctuation."),
    new_content: str = Field(description="The new content to be inserted in the document in place of the old content.")
):
    if doc_id not in docs:
        raise ValueError(f"Document with ID '{doc_id}' not found.")

    #else, update the content of the document
    docs[doc_id] = docs[doc_id].replace(old_content, new_content)     

#TODO: write a tool to return all doc ids
#TODO: write a resource to return the content of a particular doc
#TODO: write a prompt to rewrite a doc in markdown format
#TODO: write a prompt to summarise a doc


if __name__ == "__main__":
    #Start the server and listen for incoming requests using the standard input/output transport mechanism. This allows the server to communicate with clients through the console or terminal.
    mcp.run(transport="stdio")