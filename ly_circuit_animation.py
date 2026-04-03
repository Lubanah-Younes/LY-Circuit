"""
================================================================================
LY-Circuit: Animation Video Generator (FIXED)
Researcher: LUBANAH YOUNES
================================================================================
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.patches import Circle, Rectangle, FancyBboxPatch, Arrow
import matplotlib.patheffects as path_effects
import os
from datetime import datetime

# =================================================================================
# CONFIGURATION
# =================================================================================

OUTPUT_DIR = "LY_Circuit_Video"
FPS = 30
DURATION_SECONDS = 120  # 2 minutes
TOTAL_FRAMES = FPS * DURATION_SECONDS
DPI = 150  # Reduced for faster rendering
VIDEO_SIZE = (1920, 1080)  # Full HD

# Colors
COLORS = {
    "primary": "#2E7D32",
    "secondary": "#1E88E5",
    "warning": "#FF9800",
    "danger": "#E53935",
    "info": "#9C27B0",
    "glucose": "#E53935",
    "insulin": "#1E88E5",
    "circuit": "#2E7D32",
    "antidote": "#FF9800",
    "background": "#FAFAFA",
    "text": "#212121"
}

def setup_output():
    """Create output directory"""
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
    return OUTPUT_DIR


# =================================================================================
# FRAME GENERATION FUNCTIONS
# =================================================================================

class LYCircuitAnimation:
    """Generate animation frames for LY-Circuit"""
    
    def __init__(self):
        self.output_dir = setup_output()
        self.frame_count = 0
    
    def create_intro_frame(self, frame_num, total_frames):
        """Frame 0: Introduction with title"""
        fig, ax = plt.subplots(figsize=(19.2, 10.8), facecolor=COLORS["background"])
        ax.set_xlim(0, 100)
        ax.set_ylim(0, 100)
        ax.axis('off')
        
        # Fade in effect
        alpha = min(1.0, frame_num / 30)
        
        # Title
        ax.text(50, 60, "LY-Circuit", fontsize=72, fontweight='bold', 
                ha='center', color=COLORS["primary"], alpha=alpha,
                path_effects=[path_effects.withStroke(linewidth=3, foreground='white')])
        
        ax.text(50, 45, "DNA Logic Circuit for Hepatic Insulin Resistance", 
                fontsize=24, ha='center', color=COLORS["text"], alpha=alpha)
        
        ax.text(50, 30, f"Researcher: LUBANAH YOUNES", 
                fontsize=20, ha='center', color=COLORS["secondary"], alpha=alpha)
        
        ax.text(50, 20, f"Version 5.0 | {datetime.now().strftime('%Y')}", 
                fontsize=16, ha='center', color='gray', alpha=alpha)
        
        # Draw DNA helix decoration
        t = np.linspace(0, 2*np.pi, 100)
        x = 20 + 5 * np.cos(t)
        y = 70 + 10 * np.sin(t)
        ax.plot(x, y, color=COLORS["circuit"], linewidth=2, alpha=alpha*0.5)
        
        x2 = 80 + 5 * np.cos(t)
        y2 = 70 + 10 * np.sin(t)
        ax.plot(x2, y2, color=COLORS["circuit"], linewidth=2, alpha=alpha*0.5)
        
        return fig
    
    def create_cell_frame(self, frame_num, total_frames):
        """Frame 1: Show cell with insulin resistance problem"""
        fig, ax = plt.subplots(figsize=(19.2, 10.8), facecolor=COLORS["background"])
        ax.set_xlim(0, 100)
        ax.set_ylim(0, 100)
        ax.axis('off')
        
        progress = min(1.0, frame_num / 60)
        
        # Draw cell membrane (circle)
        cell = Circle((50, 50), 25, fill=False, edgecolor=COLORS["text"], linewidth=3)
        ax.add_patch(cell)
        
        # Nucleus
        nucleus = Circle((50, 55), 10, fill=True, facecolor='#E0E0E0', edgecolor=COLORS["text"], linewidth=2)
        ax.add_patch(nucleus)
        
        # Insulin molecules (outside cell)
        for i in range(int(10 * progress)):
            x = 20 + np.random.rand() * 30
            y = 60 + np.random.rand() * 20
            insulin = Circle((x, y), 1.5, facecolor=COLORS["insulin"], edgecolor='white', alpha=0.8)
            ax.add_patch(insulin)
            ax.text(x, y-2, "Insulin", fontsize=8, ha='center', color=COLORS["insulin"])
        
        # Broken receptor (X mark)
        if progress > 0.5:
            ax.plot([35, 40], [45, 50], 'r-', linewidth=3)
            ax.plot([40, 35], [45, 50], 'r-', linewidth=3)
            ax.text(37.5, 42, "Broken Receptor", fontsize=10, ha='center', color=COLORS["danger"])
        
        # Glucose molecules (outside)
        for i in range(int(15 * progress)):
            x = 65 + np.random.rand() * 20
            y = 40 + np.random.rand() * 30
            glucose = Circle((x, y), 1.2, facecolor=COLORS["glucose"], edgecolor='white', alpha=0.8)
            ax.add_patch(glucose)
            ax.text(x, y-1.5, "Glucose", fontsize=7, ha='center', color=COLORS["glucose"])
        
        # Title
        ax.text(50, 90, "The Problem: Insulin Resistance", fontsize=24, fontweight='bold',
                ha='center', color=COLORS["danger"])
        ax.text(50, 85, "Insulin is present but the cell cannot respond", fontsize=14, ha='center')
        
        return fig
    
    def create_circuit_frame(self, frame_num, total_frames):
        """Frame 2: LY-Circuit entering the cell"""
        fig, ax = plt.subplots(figsize=(19.2, 10.8), facecolor=COLORS["background"])
        ax.set_xlim(0, 100)
        ax.set_ylim(0, 100)
        ax.axis('off')
        
        progress = min(1.0, frame_num / 60)
        
        # Cell
        cell = Circle((50, 50), 25, fill=False, edgecolor=COLORS["text"], linewidth=3)
        ax.add_patch(cell)
        
        # Nucleus
        nucleus = Circle((50, 55), 10, fill=True, facecolor='#E0E0E0', edgecolor=COLORS["text"], linewidth=2)
        ax.add_patch(nucleus)
        
        # LY-Circuit nanoparticle (animated entering)
        if progress < 0.8:
            x_pos = 10 + progress * 40
        else:
            x_pos = 42
        
        # LNP with DNA helix
        lnp = Circle((x_pos, 45), 4, facecolor=COLORS["circuit"], alpha=0.7, edgecolor='white')
        ax.add_patch(lnp)
        
        # DNA helix inside
        t = np.linspace(0, 2*np.pi, 50)
        x_helix = x_pos + 1.5 * np.cos(t)
        y_helix = 45 + 1.5 * np.sin(t)
        ax.plot(x_helix, y_helix, color='white', linewidth=1.5)
        
        # Arrow showing movement
        if progress < 0.8:
            ax.arrow(20, 45, 15, 0, head_width=1.5, head_length=2, fc=COLORS["primary"], ec=COLORS["primary"])
        
        # Title
        ax.text(50, 90, "LY-Circuit Delivery", fontsize=24, fontweight='bold',
                ha='center', color=COLORS["primary"])
        ax.text(50, 85, "Lipid Nanoparticle (LNP) carrying DNA Logic Circuit", fontsize=14, ha='center')
        
        return fig
    
    def create_logic_gate_frame(self, frame_num, total_frames):
        """Frame 3: AND Gate Logic explanation"""
        fig, ax = plt.subplots(figsize=(19.2, 10.8), facecolor=COLORS["background"])
        ax.set_xlim(0, 100)
        ax.set_ylim(0, 100)
        ax.axis('off')
        
        # Input A: High Glucose
        rect_a = Rectangle((10, 60), 20, 15, facecolor=COLORS["glucose"], alpha=0.7, edgecolor='black')
        ax.add_patch(rect_a)
        ax.text(20, 67.5, "Input A", fontsize=14, fontweight='bold', ha='center', color='white')
        ax.text(20, 63, "High Glucose", fontsize=12, ha='center', color='white')
        ax.text(20, 59, "> 140 mg/dL", fontsize=10, ha='center', color='white')
        
        # Input B: Insulin Resistance
        rect_b = Rectangle((10, 35), 20, 15, facecolor=COLORS["warning"], alpha=0.7, edgecolor='black')
        ax.add_patch(rect_b)
        ax.text(20, 42.5, "Input B", fontsize=14, fontweight='bold', ha='center', color='white')
        ax.text(20, 38, "Insulin Resistance", fontsize=12, ha='center', color='white')
        ax.text(20, 34, "Signal < 0.2", fontsize=10, ha='center', color='white')
        
        # AND Gate
        and_gate = Rectangle((45, 45), 25, 20, facecolor=COLORS["secondary"], alpha=0.8, edgecolor='black')
        ax.add_patch(and_gate)
        ax.text(57.5, 55, "AND", fontsize=18, fontweight='bold', ha='center', color='white')
        ax.text(57.5, 50, "Logic Gate", fontsize=12, ha='center', color='white')
        
        # Output: Bypass Activation
        rect_out = Rectangle((80, 45), 15, 20, facecolor=COLORS["primary"], alpha=0.8, edgecolor='black')
        ax.add_patch(rect_out)
        ax.text(87.5, 55, "Output", fontsize=14, fontweight='bold', ha='center', color='white')
        ax.text(87.5, 48, "Bypass", fontsize=10, ha='center', color='white')
        ax.text(87.5, 44, "Activated", fontsize=10, ha='center', color='white')
        
        # Arrows
        ax.arrow(30, 67.5, 15, 0, head_width=1, head_length=1.5, fc='black', ec='black')
        ax.arrow(30, 42.5, 15, 0, head_width=1, head_length=1.5, fc='black', ec='black')
        ax.arrow(70, 55, 10, 0, head_width=1, head_length=1.5, fc='black', ec='black')
        
        # Title
        ax.text(50, 90, "AND Gate Logic", fontsize=24, fontweight='bold', ha='center', color=COLORS["secondary"])
        ax.text(50, 85, "Circuit activates ONLY when BOTH conditions are met", fontsize=14, ha='center')
        
        return fig
    
    def create_bypass_frame(self, frame_num, total_frames):
        """Frame 4: Bypass mechanism - opening GLUT4 channels"""
        fig, ax = plt.subplots(figsize=(19.2, 10.8), facecolor=COLORS["background"])
        ax.set_xlim(0, 100)
        ax.set_ylim(0, 100)
        ax.axis('off')
        
        progress = min(1.0, frame_num / 60)
        
        # Cell membrane
        ax.plot([20, 80], [50, 50], 'k-', linewidth=3)
        ax.fill_between([20, 80], 48, 52, alpha=0.2, color='gray')
        
        # GLUT4 channels (closed initially, open with progress)
        channels = [35, 45, 55, 65, 75]
        for i, x in enumerate(channels):
            if progress > i * 0.2:
                # Open channel
                ax.plot([x, x], [48, 52], 'g-', linewidth=3)
                ax.plot([x-2, x+2], [50, 50], 'g-', linewidth=2)
                ax.text(x, 47, "GLUT4", fontsize=8, ha='center', color=COLORS["primary"])
            else:
                # Closed channel
                ax.plot([x, x], [48, 52], 'gray', linewidth=2, linestyle='--')
        
        # Glucose entering
        for i in range(int(20 * progress)):
            x_glu = 25 + np.random.rand() * 55
            y_glu = 54 - np.random.rand() * 10
            ax.plot([x_glu, x_glu], [53, y_glu], color=COLORS["glucose"], linewidth=1, alpha=0.5)
            circle = Circle((x_glu, y_glu), 0.8, facecolor=COLORS["glucose"], alpha=0.7)
            ax.add_patch(circle)
        
        # Title
        ax.text(50, 90, "Bypass Mechanism", fontsize=24, fontweight='bold', ha='center', color=COLORS["primary"])
        ax.text(50, 85, "LY-Circuit opens GLUT4 channels directly - Glucose enters the cell!", fontsize=14, ha='center')
        
        return fig
    
    def create_safety_switch_frame(self, frame_num, total_frames):
        """Frame 5: Split-Protein Safety Switch animation"""
        fig, ax = plt.subplots(figsize=(19.2, 10.8), facecolor=COLORS["background"])
        ax.set_xlim(0, 100)
        ax.set_ylim(0, 100)
        ax.axis('off')
        
        stage = frame_num // 40  # Change stage every 40 frames
        
        # Draw split-protein fragments
        rect_a = Rectangle((30, 45), 12, 10, facecolor=COLORS["secondary"], alpha=0.8, edgecolor='black')
        ax.add_patch(rect_a)
        ax.text(36, 50, "Fragment A", fontsize=10, ha='center', va='center', color='white')
        
        rect_b = Rectangle((58, 45), 12, 10, facecolor=COLORS["secondary"], alpha=0.8, edgecolor='black')
        ax.add_patch(rect_b)
        ax.text(64, 50, "Fragment B", fontsize=10, ha='center', va='center', color='white')
        
        if stage == 0:
            # Stage 1: Fragments separate - Circuit ACTIVE
            ax.text(50, 65, "Stage 1: Circuit ACTIVE", fontsize=18, fontweight='bold', ha='center', color=COLORS["primary"])
            ax.text(50, 60, "Fragments separate → No interaction → Circuit ON", fontsize=12, ha='center')
            ax.plot([42, 58], [50, 50], '--', color='gray', linewidth=2)
            ax.text(50, 45, "Separated → Inactive", fontsize=10, ha='center')
            
        elif stage == 1:
            # Stage 2: Antidote enters
            antidote = Circle((50, 70), 5, facecolor=COLORS["antidote"], alpha=0.9, edgecolor='black')
            ax.add_patch(antidote)
            ax.text(50, 70, "Antidote\n(ABA)", fontsize=10, ha='center', va='center', color='white')
            ax.arrow(50, 65, 0, -10, head_width=1.5, head_length=2, fc=COLORS["antidote"], ec=COLORS["antidote"])
            ax.text(50, 85, "Stage 2: Antidote Administered", fontsize=18, fontweight='bold', ha='center', color=COLORS["warning"])
            
        elif stage == 2:
            # Stage 3: Fragments assemble - Circuit OFF
            assembled = Rectangle((44, 45), 12, 10, facecolor=COLORS["danger"], alpha=0.8, edgecolor='black')
            ax.add_patch(assembled)
            ax.text(50, 50, "Assembled\nComplex", fontsize=9, ha='center', va='center', color='white')
            ax.text(50, 65, "Stage 3: Circuit OFF", fontsize=18, fontweight='bold', ha='center', color=COLORS["danger"])
            ax.text(50, 60, "Fragments assembled → Circuit deactivated", fontsize=12, ha='center')
            
        return fig
    
    def create_results_frame(self, frame_num, total_frames):
        """Frame 6: Key results animation (FIXED)"""
        fig, ax = plt.subplots(figsize=(19.2, 10.8), facecolor=COLORS["background"])
        ax.set_xlim(0, 100)
        ax.set_ylim(0, 100)
        ax.axis('off')
        
        progress = min(1.0, frame_num / 60)
        
        results = [
            ("Therapeutic Response", "73.2%", 73.2, COLORS["primary"]),
            ("DKA Enhancement", "1.52x", 76.0, COLORS["warning"]),
            ("Annual Savings", "$6,400", 32.0, COLORS["secondary"]),
            ("10-Year Benefit", "$188,000", 94.0, COLORS["info"]),
            ("Organ Specificity", "100% (Liver only)", 100.0, COLORS["primary"]),
        ]
        
        for i, (label, value, numeric_value, color) in enumerate(results):
            y_pos = 75 - i * 12
            
            # Animated bar width
            bar_width = numeric_value * progress
            
            # Bar
            ax.barh(y_pos, bar_width, color=color, alpha=0.7, height=4)
            ax.text(5, y_pos, label, fontsize=12, fontweight='bold', va='center')
            ax.text(bar_width + 2, y_pos, value, fontsize=14, fontweight='bold', va='center', color=color)
        
        ax.set_xlim(0, 105)
        ax.set_ylim(20, 85)
        
        # Title
        ax.text(50, 92, "Key Results", fontsize=28, fontweight='bold', ha='center', color=COLORS["primary"])
        
        return fig
    
    def create_outro_frame(self, frame_num, total_frames):
        """Frame 7: Conclusion and credits"""
        fig, ax = plt.subplots(figsize=(19.2, 10.8), facecolor=COLORS["background"])
        ax.set_xlim(0, 100)
        ax.set_ylim(0, 100)
        ax.axis('off')
        
        alpha = min(1.0, frame_num / 30)
        
        # Main message
        ax.text(50, 65, "LY-Circuit", fontsize=48, fontweight='bold', 
                ha='center', color=COLORS["primary"], alpha=alpha)
        
        ax.text(50, 55, "A New Era in Diabetes Treatment", fontsize=24, 
                ha='center', color=COLORS["secondary"], alpha=alpha)
        
        ax.text(50, 45, "From Hormone Replacement to Cellular Reprogramming", fontsize=18, 
                ha='center', color=COLORS["text"], alpha=alpha)
        
        # Researcher
        ax.text(50, 30, "Researcher: LUBANAH YOUNES", fontsize=16, 
                ha='center', color=COLORS["warning"], alpha=alpha)
        
        ax.text(50, 25, "In-silico Pharmacology | Biocomputing | Synthetic Biology", 
                fontsize=12, ha='center', color='gray', alpha=alpha)
        
        ax.text(50, 18, f"© {datetime.now().strftime('%Y')} All Rights Reserved", 
                fontsize=10, ha='center', color='gray', alpha=alpha)
        
        return fig
    
    def generate_all_frames(self):
        """Generate all frames for the video"""
        print("\n" + "=" * 60)
        print("LY-Circuit: Generating Animation Frames")
        print("Researcher: LUBANAH YOUNES")
        print("=" * 60)
        
        # Define frame ranges for each scene
        scenes = [
            ("Intro", self.create_intro_frame, 90),
            ("Problem", self.create_cell_frame, 90),
            ("Delivery", self.create_circuit_frame, 90),
            ("Logic Gate", self.create_logic_gate_frame, 90),
            ("Bypass", self.create_bypass_frame, 90),
            ("Safety Switch", self.create_safety_switch_frame, 120),
            ("Results", self.create_results_frame, 90),
            ("Outro", self.create_outro_frame, 90),
        ]
        
        total_frames = sum(scene[2] for scene in scenes)
        print(f"\n📊 Generating {total_frames} frames...")
        
        frame_num = 0
        for scene_name, scene_func, num_frames in scenes:
            print(f"   Rendering: {scene_name} ({num_frames} frames)")
            for i in range(num_frames):
                fig = scene_func(i, num_frames)
                frame_path = os.path.join(self.output_dir, f"frame_{frame_num:06d}.png")
                fig.savefig(frame_path, dpi=DPI, bbox_inches='tight', facecolor=COLORS["background"])
                plt.close(fig)
                frame_num += 1
                
                if frame_num % 30 == 0:
                    print(f"      Progress: {frame_num}/{total_frames} frames")
        
        print(f"\n✅ All {total_frames} frames generated!")
        print(f"📁 Saved to: {self.output_dir}/")
        
        return total_frames


# =================================================================================
# MAIN EXECUTION
# =================================================================================

def main():
    print("\n" + "=" * 70)
    print(" " * 20 + "LY-Circuit Animation Video Generator (FIXED)")
    print(" " * 25 + "Researcher: LUBANAH YOUNES")
    print("=" * 70)
    
    # Create animation frames
    anim = LYCircuitAnimation()
    total_frames = anim.generate_all_frames()
    
    print(f"\n📊 Summary:")
    print(f"   Total frames: {total_frames}")
    print(f"   Duration: {total_frames / FPS:.1f} seconds")
    print(f"   Resolution: {VIDEO_SIZE[0]}x{VIDEO_SIZE[1]} pixels")
    print(f"   Quality: {DPI} DPI")
    
    print(f"\n🎉 LY-Circuit Animation Frames Generated!")
    print(f"📁 Frames saved in: {anim.output_dir}/")
    print(f"💡 To create video, use an online tool like: https://ezgif.com/")
    print("\n" + "=" * 70)


if __name__ == "__main__":
    main()