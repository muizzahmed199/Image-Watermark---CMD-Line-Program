import tkinter as tk                      # Import Tkinter and alias it as 'tk' for shorter names.
from tkinter import filedialog, messagebox # Import common Tkinter dialogs: file pickers and pop-up messages.
from PIL import Image, ImageDraw, ImageFont # Import Pillow tools to load images, draw text, and load fonts.


# --- Functions ---
def upload_image():
    global img_path                                      # We’ll assign to the module-level variable 'img_path' here.
    img_path = filedialog.askopenfilename(               # Open a "choose file" dialog and return the selected path.
        filetypes=[("Image files", "*.jpg *.jpeg *.png")]# Limit selectable files to JPEG/PNG images.
    )
    if img_path:                                         # If the user picked a file (not canceled)...
        messagebox.showinfo("Image Selected", f"Selected: {img_path}")  # Show a confirmation popup.


def add_watermark():
    if not img_path:  # Guard: ensure an image was chosen first.
        messagebox.showwarning("No Image", "Please upload an image first.")
        return

    watermark_text = entry_watermark.get()  # Read the text the user typed into the Entry widget.
    if not watermark_text:  # Guard: ensure there is some text to draw.
        messagebox.showwarning("No Text", "Please enter watermark text.")
        return

    # Open the image
    img = Image.open(img_path).convert("RGBA")  # Load the image and ensure it has an alpha channel (RGBA).

    # Make a transparent overlay for watermark
    txt_layer = Image.new("RGBA", img.size,
                          (255, 255, 255, 0))  # Create a fully transparent image the same size as 'img'.
    draw = ImageDraw.Draw(txt_layer)  # Get a drawing context for that transparent layer.

    # Font (default or you can use your own .ttf)
    font = ImageFont.load_default()  # Use the default bitmap font (simple and always available).
    # (Optional) You could use ImageFont.truetype("YourFont.ttf", font_size)
    bbox = draw.textbbox((0, 0), watermark_text, font=font)  # Returns (left, top, right, bottom)
    text_width = bbox[2] - bbox[0]  # right - left
    text_height = bbox[3] - bbox[1]  # bottom - top
    # Position bottom right
    # text_width, text_height = draw.textsize(watermark_text, font=font)  # Measure the drawn text size in pixels.
    position = (img.size[0] - text_width - 10,
                img.size[1] - text_height - 10)  # Bottom-right corner with a 10px margin.

    # Draw watermark
    draw.text(position, watermark_text, fill=(255, 255, 255, 128),
              font=font)  # Draw semi-transparent white text (alpha=128).

    # Combine original image with watermark
    watermarked = Image.alpha_composite(img, txt_layer)  # Blend the transparent text layer over the original image.
    watermarked = watermarked.convert("RGB")  # Drop alpha channel so JPEG saving works cleanly.

    # Save new image
    save_path = filedialog.asksaveasfilename(  # Open a "save as" dialog to choose the output path/name.
        defaultextension=".jpg",  # Default to saving as .jpg if no extension is typed.
        filetypes=[("JPEG files", "*.jpg"), ("PNG files", "*.png")]  # Let user choose JPG or PNG.
    )
    if save_path:  # If the user didn’t cancel…
        watermarked.save(save_path)  # Write the watermarked image to disk.
        messagebox.showinfo("Success", f"Watermarked image saved to {save_path}")  # Confirm success.



# --- GUI ---
root = tk.Tk()                                           # Create the main application window.
root.title("Watermark App")                              # Set the window title.

tk.Label(root, text="Enter watermark text:").pack(pady=5) # A label telling the user what to type.
entry_watermark = tk.Entry(root, width=40)               # A single-line text input for the watermark string.
entry_watermark.pack(pady=5)                             # Put the Entry on the window with vertical padding.

tk.Button(root, text="Upload Image", command=upload_image).pack(pady=10) # Button to choose an image; calls upload_image().
tk.Button(root, text="Add Watermark", command=add_watermark).pack(pady=10) # Button to process and save; calls add_watermark().

img_path = None                                          # Initialize the global image path variable as “no image yet”.
root.mainloop()                                          # Start Tkinter’s event loop (keeps the window responsive).







