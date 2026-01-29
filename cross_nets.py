def calculate_cross_nets(sheet_length, sheet_width, box_length, box_width, box_height):
    # Calculate the dimensions of the cross-shaped net
    net_length = box_length + 2 * box_height  # Total length of the net
    net_width = box_width + 2 * box_height   # Total width of the net

    # Check how many nets can fit in the sheet
    nets_in_length = sheet_length // net_length
    nets_in_width = sheet_width // net_width

    # Total number of nets that can be cut from the sheet
    total_nets = nets_in_length * nets_in_width

    return total_nets

# Example usage
if __name__ == '__main__':
    sheet_length = 100  # Example sheet length
    sheet_width = 100   # Example sheet width
    box_length = 20     # Example box length
    box_width = 10      # Example box width
    box_height = 5      # Example box height

    total_nets = calculate_cross_nets(sheet_length, sheet_width, box_length, box_width, box_height)
    print(f'Total cross-shaped nets that can be cut: {total_nets}')