import math
import numpy as np
import matplotlib.pyplot as plt

def calculate_and_plot_hplc_peak():
    print("--- HPLC Gaussian Peak Calculator with Graph ---")
    try:
        # Taking inputs from the user
        H = float(input("Enter Maximum Peak Height (H) in mAU: "))
        tR = float(input("Enter Retention Time (tR) in minutes: "))
        sigma = float(input("Enter Standard Deviation (sigma) in minutes: "))
        t_target = float(input("Enter the specific Time (t) to calculate signal at: "))
        
        if sigma <= 0:
            print("\n[Error] Standard deviation (sigma) must be greater than zero!")
            return

        # 1. Calculating detector signal at the specific target time
        exponent = -((t_target - tR) ** 2) / (2 * (sigma ** 2))
        signal_target = H * math.exp(exponent)
        
        print("\n---------------- RESULT ----------------")
        print(f"The detector signal height f({t_target}) at {t_target} minutes is: {signal_target:.3f} mAU")
        print("----------------------------------------")
        print("Generating graph... Please check the popup window.")

        # 2. Generating data points for plotting (Range: tR +/- 4*sigma)
        t_plot = np.linspace(tR - 4 * sigma, tR + 4 * sigma, 1000)
        f_plot = H * np.exp(-((t_plot - tR) ** 2) / (2 * (sigma ** 2)))

        # 3. Designing the graph using Matplotlib
        plt.figure(figsize=(8, 5))
        
        # Plotting the main Gaussian chromatographic peak
        plt.plot(t_plot, f_plot, color='#1f77b4', linewidth=2.5, label='Chromatographic Peak')
        
        # Adding a vertical line for Retention Time (tR)
        plt.axvline(x=tR, color='green', linestyle='--', alpha=0.6, label=f'tR = {tR} min')
        
        # Marking the specific target point with a red scatter dot
        plt.scatter(t_target, signal_target, color='red', zorder=5, s=100, 
                    label=f'Target f({t_target}) = {signal_target:.3f} mAU')
        
        # Drawing dotted projection lines to axes for the target point
        plt.vlines(x=t_target, ymin=0, ymax=signal_target, color='red', linestyle=':', alpha=0.7)
        plt.hlines(y=signal_target, xmin=tR - 4 * sigma, xmax=t_target, color='red', linestyle=':', alpha=0.7)

        # Configuring plot titles and axis labels
        plt.title('HPLC Simulation: Generated Chromatographic Peak', fontsize=14, fontweight='bold', pad=15)
        plt.xlabel('Time (minutes)', fontsize=11)
        plt.ylabel('Signal Intensity (mAU)', fontsize=11)
        plt.grid(True, linestyle='--', alpha=0.5)
        plt.legend(loc='upper right', fontsize=10)
        
        # Setting axis limits dynamically based on inputs
        plt.xlim(tR - 4 * sigma, tR + 4 * sigma)
        plt.ylim(0, H + H * 0.1)

        # Display the interactive window
        plt.show()
        
    except ValueError:
        print("\n[Error] Please enter valid numerical values.")

# Command to execute the calculator function
calculate_and_plot_hplc_peak()
