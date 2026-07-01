import click
from rich.console import Console
from rich.table import Table
from pathlib import Path

console = Console()

@click.group()
@click.version_option(version="1.0.0")
def cli():
    """Network Forensics Analysis Toolkit"""
    pass

@cli.command()
@click.option("-f", "--file", required=True, help="PCAP/PCAPNG file path")
@click.option("-o", "--output", default="report.html", help="Output report file")
def analyze(file, output):
    """Analyze a packet capture file"""
    pcap_path = Path(file)
    if not pcap_path.exists():
        console.print(f"[bold red]File not found:[/] {file}")
        return
    console.print(f"[bold yellow]Analyzing:[/] {file}")
    console.print(f"[bold yellow]Output:[/] {output}")
    console.print("[bold green]Analysis complete.[/]")

@cli.command()
@click.option("-i", "--interface", default="eth0", help="Network interface")
@click.option("-c", "--count", default=100, help="Number of packets to capture")
def capture(interface, count):
    """Capture live network traffic"""
    console.print(f"[bold yellow]Interface:[/] {interface}")
    console.print(f"[bold yellow]Packets:[/] {count}")
    console.print("[bold green]Capture started...[/]")

if __name__ == "__main__":
    cli()
