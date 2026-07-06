# run_interweave_plot.py
import sys
from interweave import generate_kolam

if __name__ == "__main__":
    # Read command-line arguments
    design_type = sys.argv[1]        # "random" or "number"
    kolam_style = sys.argv[2]        # "simpleline", "diamondloop", "spiralnexus"
    kolam_number = sys.argv[3] if len(sys.argv) > 3 else None

    generate_kolam(design_type, kolam_style, kolam_number)
