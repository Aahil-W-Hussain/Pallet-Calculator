import tkinter as tk
from tkinter import messagebox


def calculate_pallets():
    try:
        # Inputs
        unit_length = float(entry_length.get())
        unit_breadth = float(entry_breadth.get())
        unit_height = float(entry_height.get())
        total_units_required = int(entry_units.get())
        total_weight = float(entry_weight.get())
        stack_option = stack_var.get()
        allow_stacking = stack_option == "Yes"

        # Constants
        pallet_sizes = [
            (120, 80),
            (120, 100),
            (120, 120),
            (100, 100),
            (80, 80),
        ]
        pallet_height_limit = 135.0
        pallet_weight_limit = 480.0

        unit_weight = total_weight / total_units_required

        # Clear output
        output_text.delete(1.0, tk.END)
        output_text.insert(tk.END, "Number of pallets required for each size:\n\n")

        # Calculation for each pallet size
        for pallet_length, pallet_breadth in pallet_sizes:
            units_length = int(pallet_length // unit_length)
            units_breadth = int(pallet_breadth // unit_breadth)
            units_per_layer = units_length * units_breadth

            pallet_volume_cm3 = pallet_length * pallet_breadth * pallet_height_limit
            pallet_volume_m3 = pallet_volume_cm3 / 1_000_000.0

            units_based_on_weight = int(pallet_weight_limit // unit_weight)
            units_per_pallet = min(units_per_layer, units_based_on_weight)

            final_height = unit_height  # Default to single layer height

            if allow_stacking:
                units_in_height_by_height_limit = int(pallet_height_limit // unit_height)
                units_in_height_by_weight_limit = int(
                    pallet_weight_limit // (unit_weight * units_per_layer)
                )
                units_in_height = min(units_in_height_by_height_limit, units_in_height_by_weight_limit)

                units_per_pallet = units_per_layer * units_in_height
                final_height = unit_height * units_in_height

            pallets_required = -(-total_units_required // units_per_pallet)  # Ceiling division
            units_on_last_pallet = total_units_required % units_per_pallet or units_per_pallet

            wasted_length = pallet_length - (units_length * unit_length)
            wasted_breadth = pallet_breadth - (units_breadth * unit_breadth)

            # Display results for current pallet size
            output_text.insert(
                tk.END,
                f"Pallet ({pallet_length}x{pallet_breadth} cm):\n"
                f" - Pallet volume: {pallet_volume_m3:.2f} m³\n"
                f" - Shippers per pallet (with stacking): {units_per_pallet}\n"
                f" - Shippers per pallet (without stacking): {units_per_layer}\n"
                f" - Pallets required: {pallets_required}\n"
                f" - Shippers on last pallet: {units_on_last_pallet}\n"
                f" - Wasted space (Length): {wasted_length / 2:.2f} cm\n"
                f" - Wasted space (Breadth): {wasted_breadth / 2:.2f} cm\n"
                f" - Weight of one shipper: {unit_weight:.2f} kg\n"
                f" - Final pallet height with shippers: {final_height + 15:.2f} cm\n\n"
            )

    except ValueError as e:
        messagebox.showerror("Input Error", f"Please enter valid inputs: {e}")


# GUI Setup
root = tk.Tk()
root.title("Pallet Calculator")
root.geometry("600x600")

# Input Fields
tk.Label(root, text="Enter shipper dimensions (cm)").grid(row=0, column=0, columnspan=2, pady=5)
tk.Label(root, text="Length:").grid(row=1, column=0, sticky="e")
entry_length = tk.Entry(root)
entry_length.grid(row=1, column=1)

tk.Label(root, text="Breadth:").grid(row=2, column=0, sticky="e")
entry_breadth = tk.Entry(root)
entry_breadth.grid(row=2, column=1)

tk.Label(root, text="Height:").grid(row=3, column=0, sticky="e")
entry_height = tk.Entry(root)
entry_height.grid(row=3, column=1)

tk.Label(root, text="Total number of shippers:").grid(row=4, column=0, sticky="e")
entry_units = tk.Entry(root)
entry_units.grid(row=4, column=1)

tk.Label(root, text="Total weight of all shippers (kg):").grid(row=5, column=0, sticky="e")
entry_weight = tk.Entry(root)
entry_weight.grid(row=5, column=1)

tk.Label(root, text="Allow stacking?").grid(row=6, column=0, sticky="e")
stack_var = tk.StringVar(value="No")
tk.OptionMenu(root, stack_var, "Yes", "No").grid(row=6, column=1)

# Buttons
tk.Button(root, text="Calculate", command=calculate_pallets).grid(row=7, column=0, columnspan=2, pady=10)

# Output Text Box
output_text = tk.Text(root, height=20, width=70)
output_text.grid(row=8, column=0, columnspan=2, pady=5)

# Run GUI
root.mainloop()
