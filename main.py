from tkinter import *
from tkinter import ttk
from tkinter import filedialog
import re
import sys
import os


WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
BG_COLOR = "#E6F3FF"


class TkWindowExtractor:
    """
    The main window Class that handles all the tkinter and the regex calulations
    """

    def __init__(self) -> None:
        """
        The Initilizer function for the class
        :rtype: None
        :returns: None
        """
        self._tk_class = Tk()
        self._tk_class.title("PEM")
        self._tk_class.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self._tk_class.resizable(True,True)
        
        self._tk_class.configure(bg=BG_COLOR)
        
        self._style = ttk.Style(self._tk_class)
        self._style.theme_use('default')
        
        # Configure custom styles with blue theme
        self._style.configure('Custom.TFrame', background=BG_COLOR)
        self._style.configure('MainFrame.TFrame',
                            background=BG_COLOR,
                            relief='groove',
                            borderwidth=2)
        self._style.configure('Custom.TLabel', 
                            background=BG_COLOR,
                            foreground='#003366',
                            font=('Arial', 12))
        self._style.configure('Title.TLabel',
                            background=BG_COLOR,
                            foreground='#002244',
                            font=('Arial', 14, 'bold'))
        self._style.configure('Custom.TEntry',
                            fieldbackground='#FFFFFF',
                            foreground='#003366')
        self._style.configure('Execute.TButton',
                     background='#004080',
                     foreground='white',
                     font=('Arial', 11, 'bold'),
                     padding=5)
        self._style.map('Execute.TButton',
                background=[('active', '#005fb3')],
                foreground=[('active', 'white')])
        
        self._style.configure('FileSelect.TButton',
                     background='#004080',
                     foreground='white',
                     font=('Arial', 11),
                     padding=5)
        self._style.map('FileSelect.TButton',
                background=[('active', '#005fb3')],
                foreground=[('active', 'white')])
        
        self.init_window()


    def init_window(self) -> None:
        """
        function to initilize the window and it's components
        :rtype: None
        :returns: None
        """
        # Main container for better organization
        main_container = ttk.Frame(self._tk_class, style='Custom.TFrame')
        main_container.pack(fill=BOTH, expand=True, padx=20, pady=20)

        # Regex Section
        regex_section = ttk.Frame(main_container, style='MainFrame.TFrame')
        regex_section.pack(fill=X, padx=10, pady=10)
        
        # Regex Title
        regex_title = ttk.Label(regex_section,
                              text="Regex Pattern Extractor",
                              style='Title.TLabel')
        regex_title.pack(anchor=W, padx=15, pady=10)
        
        # Regex Input Frame
        regex_frame = ttk.Frame(regex_section, style='Custom.TFrame')
        regex_frame.pack(fill=X, padx=15, pady=5)
        
        regex_label = ttk.Label(regex_frame,
                              text="Enter Pattern:",
                              style='Custom.TLabel')
        regex_label.pack(side=LEFT, padx=5)
        
        self._regex_entry = ttk.Entry(regex_frame,
                                    width=40,
                                    style='Custom.TEntry')
        self._regex_entry.pack(side=LEFT, padx=5)

        # Add Execute Button
        execute_frame = ttk.Frame(regex_section, style='Custom.TFrame')
        execute_frame.pack(fill=X, padx=15, pady=10)

        self._execute_button = ttk.Button(execute_frame,
                                        text="Extract Pattern",
                                        style='Execute.TButton',
                                        command=self.compute_regex)
        self._execute_button.pack(side=LEFT, padx=5)


        # Image Loader Section
        image_section = ttk.Frame(main_container, style='MainFrame.TFrame')
        image_section.pack(fill=BOTH, expand=True, padx=10, pady=10)

        # Image Section Title
        image_title = ttk.Label(image_section,
                               text="Image Loader",
                               style='Title.TLabel')
        image_title.pack(anchor=W, padx=15, pady=10)


        # File selection frame
        file_frame = ttk.Frame(image_section, style='Custom.TFrame')
        file_frame.pack(fill=X, padx=15, pady=5)

        # File selection button
        self._select_button = ttk.Button(file_frame,
                                        text="Select File",
                                        style='FileSelect.TButton',
                                        command=self.select_file)
        self._select_button.pack(side=LEFT, padx=5)

        # File path label
        self._file_path_var = StringVar()
        self._file_path_var.set("No file selected")
        self._file_path_label = ttk.Label(file_frame,
                                         textvariable=self._file_path_var,
                                         style='Custom.TLabel')
        self._file_path_label.pack(side=LEFT, padx=10)

        # Content preview frame
        self._preview_frame = ttk.Frame(image_section, style='Custom.TFrame')
        self._preview_frame.pack(fill=BOTH, expand=True, padx=15, pady=10)


    def select_file(self):
        """
        Opens file explorer dialog and displays selected file
        """
        file_path = filedialog.askopenfilename(
            title="Select a file",
            filetypes=[
                ("Image files", "*.png *.jpg *.jpeg *.gif *.bmp"),
                ("Text files", "*.txt"),
                ("Binary files", "*.bin"),
                ("All files", "*.*")
            ]
        )
        if file_path:
            self._file_path_var.set(os.path.basename(file_path))
            self._current_file_path = file_path
            
            try:
                if file_path.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.bmp')):
                    from PIL import Image, ImageTk
                    
                    for widget in self._preview_frame.winfo_children():
                        widget.destroy()
                    
                    image = Image.open(file_path)
                    display_size = (300, 300)
                    image.thumbnail(display_size, Image.Resampling.LANCZOS)
                    photo = ImageTk.PhotoImage(image)
                    
                    image_label = ttk.Label(self._preview_frame, image=photo)
                    image_label.image = photo 
                    image_label.pack(pady=10)
                
                elif file_path.lower().endswith('.txt'):
                    # Clear previous content
                    for widget in self._preview_frame.winfo_children():
                        widget.destroy()
                    
                    with open(file_path, 'r') as f:
                        preview_text = f.read(200) + '...' if len(f.read()) > 200 else f.read()
                        text_preview = Text(self._preview_frame, height=10, width=40)
                        text_preview.insert('1.0', preview_text)
                        text_preview.config(state='disabled')
                        text_preview.pack(pady=10)
                        
            except Exception as e:
                self._file_path_var.set(f"Error loading file: {str(e)}")


    def compute_regex(self):
        """
        function to compute the regex from the entry and the selected file.
        If the regex matches full JPEG images, they are extracted to disk.
        :rtype: None
        :returns: None
        """
        import codecs

        try:
            pattern = self._regex_entry.get()
            if not pattern:
                return

            if not hasattr(self, '_current_file_path'):
                return

            with open(self._current_file_path, "rb") as file:
                content = file.read()

            regex_bytes = codecs.decode(pattern, "unicode_escape").encode("latin1")

            matches = re.findall(regex_bytes, content, flags=re.DOTALL)

            if not matches:
                print("No matches found.")
                return

            text_matches = []
            for i, match in enumerate(matches):
                if isinstance(match, bytes):
                    preview = match[:50].decode("latin1", errors="replace")
                    text_matches.append(preview)

                    out_path = f"extracted_{i}.bin"
                    with open(out_path, "wb") as out_file:
                        out_file.write(match)
                    print(f"Saved: {out_path}")
                else:
                    text_matches.append(str(match))

            print(f"Found {len(matches)} matches")
            print(f"Preview of matches: {text_matches}")

        except Exception as e:
            print(f"Error: {str(e)}")

        

    

    def run(self) -> None:
        """
        function to run the app
        :rtype: None
        :returns: None
        """
        self._tk_class.mainloop()


def main():
    app = TkWindowExtractor()
    app.run()



if __name__ == "__main__":
    main()