import typer
from dotenv import load_dotenv
import os
import json
from rich.console import Console
from rich.panel import Panel
import numpy as np

# Import the core logic from our src folder
from src.gemini_analyzer import analyze_text_with_gemini
from src.embedding_generator import get_text_embedding

# Initialize rich console for better terminal output
console = Console()

# Create a Typer application
app = typer.Typer()

# Load environment variables from a .env file
load_dotenv()

def get_api_key():
    """Fetches the Google API key from environment variables."""
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        console.print("[bold red]Error: GOOGLE_API_KEY not found.[/bold red]")
        console.print("Please create a `.env` file in the project root and add `GOOGLE_API_KEY='your_key_here'`.")
        raise typer.Exit(code=1)
    return api_key

@app.command()
def analyze(
    text: str = typer.Argument(..., help="The text to analyze for toxicity."),
    show_embedding: bool = typer.Option(False, "--show-embedding", "-e", help="Display the sentence embedding vector.")
):
    """
    Analyzes a given text for toxicity using BERT embeddings and the Gemini API.
    """
    api_key = get_api_key()

    console.print(f"[bold]Analyzing text:[/] '{text}'")

    with console.status("[bold green]Analyzing with Gemini...[/bold green]", spinner="dots") as status:
        # --- Gemini Analysis ---
        gemini_result = analyze_text_with_gemini(text, api_key)
        
        if "error" in gemini_result:
            console.print("[bold red]Failed to get analysis from Gemini.[/bold red]")
            console.print(f"Error: {gemini_result['error']}")
            console.print(f"Raw Response: {gemini_result.get('raw_response', 'N/A')}")
            raise typer.Exit(code=1)
        
        status.update("[bold green]Generating BERT embedding...[/bold green]")
        
        # --- BERT Embedding ---
        embedding = get_text_embedding(text)

    console.print("\n[bold blue]--- Toxicity Analysis ---[/bold blue]")
    
    # Create a panel with the Gemini analysis results
    output_panel = Panel(
        json.dumps(gemini_result, indent=2),
        title="[bold cyan]Gemini Analysis[/bold cyan]",
        border_style="cyan",
        expand=True
    )
    console.print(output_panel)

    if show_embedding:
        console.print("\n[bold blue]--- Sentence Embedding ---[/bold blue]")
        # Create a panel for the embedding
        embedding_panel = Panel(
            f"[dim]Vector Shape: {embedding.shape}\n[/dim]" +
            f"{np.array2string(embedding, precision=4, max_line_width=console.width - 4)}",
            title="[bold magenta]BERT Embedding Vector[/bold magenta]",
            border_style="magenta",
            expand=True
        )
        console.print(embedding_panel)

if __name__ == "__main__":
    app()
