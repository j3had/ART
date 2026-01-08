#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
J_ART - ASCII Art Name Generator
Author: JEHAD
Description: Convert names into beautiful, colorful ASCII art
License: MIT
"""

import sys
import os
from pyfiglet import Figlet
from termcolor import colored
import random

class NameArtist:
    def __init__(self):
        self.colors = ['red', 'green', 'yellow', 'blue', 'magenta', 'cyan', 'white']
        self.fonts = [
            'standard', 'banner', 'big', 'block', 'bubble', 'digital', 
            'lean', 'mini', 'script', 'shadow', 'slant', 'small', 
            'smscript', 'smshadow', 'smslant', 'speed', 'term'
        ]
        self.decorations = ['═', '─', '█', '▓', '▒', '░', '●', '○', '◆', '◇']
    
    def get_ascii_art(self, text, font='standard'):
        """Convert text to ASCII Art"""
        try:
            fig = Figlet(font=font)
            return fig.renderText(text)
        except:
            fig = Figlet(font='standard')
            return fig.renderText(text)
    
    def colorize_art(self, art, color_mode='rainbow'):
        """Colorize the ASCII art"""
        lines = art.split('\n')
        colored_lines = []
        
        if color_mode == 1:  # Random
            for line in lines:
                if line.strip():
                    color = random.choice(self.colors)
                    colored_lines.append(colored(line, color))
                else:
                    colored_lines.append(line)
        
        elif color_mode == 2:  # Rainbow
            for i, line in enumerate(lines):
                if line.strip():
                    color = self.colors[i % len(self.colors)]
                    colored_lines.append(colored(line, color))
                else:
                    colored_lines.append(line)
        
        elif color_mode == 3:  # Gradient
            color_idx = 0
            for line in lines:
                if line.strip():
                    color = self.colors[color_idx % len(self.colors)]
                    colored_lines.append(colored(line, color))
                    color_idx += 1
                else:
                    colored_lines.append(line)
        
        elif color_mode == 4:  # Single Color (Red)
            for line in lines:
                if line.strip():
                    colored_lines.append(colored(line, 'red'))
                else:
                    colored_lines.append(line)
        
        elif color_mode == 5:  # Single Color (Yellow)
            for line in lines:
                if line.strip():
                    colored_lines.append(colored(line, 'yellow'))
                else:
                    colored_lines.append(line)
        
        elif color_mode == 6:  # Single Color (Cyan)
            for line in lines:
                if line.strip():
                    colored_lines.append(colored(line, 'cyan'))
                else:
                    colored_lines.append(line)
        
        return '\n'.join(colored_lines)
    
    def create(self, name, font=0, color_mode=2, bold=False, underline=False, blink=False):
        """Create the colorful ASCII art"""
        font_name = self.fonts[font] if font < len(self.fonts) else self.fonts[0]
        art = self.get_ascii_art(name, font_name)
        
        attrs = []
        if bold:
            attrs.append('bold')
        if underline:
            attrs.append('underline')
        if blink:
            attrs.append('blink')
        
        if attrs:
            art = colored(art, attrs=attrs)
        
        colored_art = self.colorize_art(art, color_mode)
        return colored_art
    
    def clear_screen(self):
        """Clear terminal screen"""
        os.system('clear' if os.name == 'posix' else 'cls')
    
    def show_fonts_menu(self):
        """Display available fonts with numbers"""
        print(colored("\n📝 AVAILABLE FONTS:", 'cyan', attrs=['bold']))
        print(colored("─" * 50, 'cyan'))
        for idx, font in enumerate(self.fonts, 1):
            print(colored(f"  {idx}. {font.upper()}", 'white'))
        print(colored("─" * 50, 'cyan'))
    
    def show_colors_menu(self):
        """Display color modes with numbers"""
        print(colored("\n🎨 COLOR MODES:", 'cyan', attrs=['bold']))
        print(colored("─" * 50, 'cyan'))
        modes = [
            "Random Colors",
            "Rainbow (Line by Line)",
            "Gradient",
            "Single Color (Red)",
            "Single Color (Yellow)",
            "Single Color (Cyan)"
        ]
        for idx, mode in enumerate(modes, 1):
            print(colored(f"  {idx}. {mode}", 'white'))
        print(colored("─" * 50, 'cyan'))
    
    def show_effects_menu(self):
        """Display text effects with numbers"""
        print(colored("\n✨ TEXT EFFECTS:", 'cyan', attrs=['bold']))
        print(colored("─" * 50, 'cyan'))
        effects = [
            "Bold Text",
            "Underline Text",
            "Blink Effect"
        ]
        for idx, effect in enumerate(effects, 1):
            print(colored(f"  {idx}. {effect}", 'white'))
        print(colored("─" * 50, 'cyan'))

def get_numbered_input(prompt, max_value):
    """Get valid numbered input from user"""
    while True:
        try:
            value = int(input(colored(prompt, 'yellow', attrs=['bold'])))
            if 1 <= value <= max_value:
                return value - 1
            else:
                print(colored(f"❌ Please enter a number between 1 and {max_value}!", 'red'))
        except ValueError:
            print(colored("❌ Invalid input! Please enter a number.", 'red'))

def get_yes_no_input(prompt):
    """Get yes/no input from user"""
    while True:
        response = input(colored(prompt, 'yellow', attrs=['bold'])).lower()
        if response in ['y', 'yes', '1']:
            return True
        elif response in ['n', 'no', '0']:
            return False
        else:
            print(colored("❌ Please enter 'y' or 'n'", 'red'))

def main():
    artist = NameArtist()
    
    artist.clear_screen()
    
    # Create header with JEHAD
    header_art = artist.get_ascii_art("JEHAD", 'banner')
    
    # Color JEHAD alternating red and yellow
    lines = header_art.split('\n')
    colored_header = []
    for i, line in enumerate(lines):
        if line.strip():
            color = 'red' if i % 2 == 0 else 'yellow'
            colored_header.append(colored(line, color, attrs=['bold']))
        else:
            colored_header.append(line)
    
    print('\n'.join(colored_header))
    print()
    print(colored("═" * 60, 'magenta', attrs=['bold']))
    print(colored("J_ART - ASCII Art Name Generator v1.0", 'magenta', attrs=['bold']))
    print(colored("═" * 60, 'magenta', attrs=['bold']))
    print()
    
    # Get user's name
    while True:
        name = input(colored("Enter your name: ", 'green', attrs=['bold']))
        if name.strip():
            break
        print(colored("❌ Name cannot be empty!", 'red'))
    
    print()
    
    # Select font
    artist.show_fonts_menu()
    font_idx = get_numbered_input(f"Choose a font (1-{len(artist.fonts)}): ", len(artist.fonts))
    
    # Select color mode
    artist.show_colors_menu()
    color_mode = get_numbered_input("Choose a color mode (1-6): ", 6)
    
    # Select effects
    print()
    bold = get_yes_no_input("Add Bold effect? (y/n): ")
    underline = get_yes_no_input("Add Underline effect? (y/n): ")
    blink = get_yes_no_input("Add Blink effect? (y/n): ")
    
    # Get decoration choice
    print()
    print(colored("\n🎭 DECORATIONS:", 'cyan', attrs=['bold']))
    print(colored("─" * 50, 'cyan'))
    for idx, deco in enumerate(artist.decorations, 1):
        print(colored(f"  {idx}. {deco * 10}", 'white'))
    print(colored("─" * 50, 'cyan'))
    deco_idx = get_numbered_input("Choose a decoration (1-10): ", len(artist.decorations))
    decoration = artist.decorations[deco_idx]
    
    print()
    print(colored("═" * 60, 'cyan', attrs=['bold']))
    print()
    
    # Display decoration top
    decoration_line = decoration * 30
    print(colored(decoration_line, 'cyan'))
    print()
    
    # Display result
    result = artist.create(name, font_idx, color_mode + 1, bold, underline, blink)
    print(result)
    
    print()
    
    # Display decoration bottom
    print(colored(decoration_line, 'cyan'))
    print()
    print(colored("═" * 60, 'cyan', attrs=['bold']))
    
    # Ask if user wants to create another
    print()
    if get_yes_no_input("Create another art? (y/n): "):
        main()
    else:
        print(colored("\n👋 Thank you for using J_ART!", 'green', attrs=['bold']))
        print(colored("Goodbye!", 'magenta'))

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print(colored("\n\n⚠️  Program terminated by user!", 'yellow', attrs=['bold']))
    except Exception as e:
        print(colored(f"❌ ERROR: {str(e)}", 'red', attrs=['bold']))
