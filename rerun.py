"""Execute the saved notebook with the active Python environment."""
from pathlib import Path
import sys
import nbformat
from nbclient import NotebookClient
from jupyter_client import KernelManager

folder = Path(__file__).resolve().parent
book = nbformat.read(folder / "PriceWise.ipynb", as_version=4)
manager = KernelManager(kernel_name="python3")
manager.kernel_spec.argv[0] = sys.executable
client = NotebookClient(book, km=manager, timeout=120, record_timing=False)
client.execute(cleanup_kc=True)
nbformat.validate(book)
cells = [cell for cell in book.cells if cell.cell_type == "code"]
assert all(cell.execution_count is not None for cell in cells)
assert sum("image/png" in out.get("data", {}) for cell in cells
           for out in cell.outputs) == 2
for cell in cells:
    for output in cell.outputs:
        if "MAE fell" in output.get("text", ""):
            print(output.text.strip())
nbformat.write(book, folder / "PriceWise-rerun.ipynb")
