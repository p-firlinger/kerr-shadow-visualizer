import numpy as np
from src.calculations import KerrMetric
from src.integration import GeodesicIntegrator
from src.observer import Observer
from src.visualization import Visualizer
from src. shadow_visualization import ShadowCalculator

def main():
    """
    Asks for user input and performs either 3D visualization, shadow visualization or data acquisition
    """
    print("Kerr Black Hole Geodesic Simulator:\n \n")

    while True:
        try:
            mode = str(input("Choose mode: Geodesic (g), shadow data acquisition (d) or shadow visualization (s): ")).lower()
            break
        except ValueError:
            print("Choose a valid mode.")
    #get user input for mass and spin
    if mode == "g":
        while True:
            try:
                M = float(input("Mass of the black hole: M = "))
                a = float(input("Spin-parameter a (0 <= a <= M): a= "))
                if 0 <= a <= M and M > 0:
                    break
                else:
                    print("Mass must be positive, spin-parameter must be between 0 and M.")
            
            except ValueError:
                print("Please choose numerical values for spin and mass.")

        #initialize Kerr metric
        kerr = KerrMetric(M, a)

        #get user input for initial conditions
        print("Supply initial conditions (t0, r0, theta0, phi0), (p_r0, p_theta0, p_phi0):\n")
        while True:
            try: 
                t0 = float(input("t0 = "))
                r0 = float(input("r0 = "))
                theta0 = float(input("theta0 (rad.) = "))
                phi0 = float(input("phi0 (rad.) = "))

                p_r0 = float(input("p_r0 = "))
                p_theta0 = float(input("p_theta0 (rad.) = "))
                p_phi0 = float(input("p_phi0 (rad.) = "))
                break
            except ValueError:
                print("Please enter numerical values for the initial conditions")

        print("Supply initial and final affine parameter values lambda0 and lambda1:\n")
        while True:
            try:
                lambda0 = float(input("lambda0 = "))
                lambda1 = float(input("lambda1 = "))
                break
            except ValueError:
                print("Please supply valid numerical values for the affine parameter.")

        print("Supply a maximum step size:\n")
        while True:
            try:
                step = float(input("max_step = "))
                break
            except ValueError:
                print("Please provide a valid numerical value.")
        
        lambda_span = (lambda0, lambda1)
            
        S0 = np.array([t0, r0, theta0, phi0, p_r0, p_theta0, p_phi0])
        
        #calculate the geodesic
        integrator = GeodesicIntegrator(kerr, M)
        solution = integrator.integrate(S0, lambda_span, step)

        #visualize the geodesic
        print("Supply a limit for the axes for a better visualization:\n")
        while True:
            try: 
                axis_limit = float(input("ax_limit = "))
                break
            except ValueError:
                print("Please provide a numerical value.")
        visualizer = Visualizer(M, a)
        visualizer.plot_geodesics((solution.y[1], solution.y[2], solution.y[3]), axis_limit)

    if mode == "s":
        print("Kerr Black Hole Shadow Simulator:\n \n")
        print("Please supply a valid observer position:\n")
        while True:
            try: 
                r_obs = float(input("r_obs = "))
                theta_obs = float(input("theta_obs (rad.) = "))
                phi_obs = float(input("phi_obs (rad.) = ")) 
                break
            except ValueError:
                print("Please enter valid numerical values.")
        
        print("Please enter mass and spin parameters: \n")

        while True:
            try:
                M = float(input("M = "))
                a = float(input("a = "))
                if 0 <= a <= M and M > 0:
                    break
                else: 
                    print("Invalid values.")

            except ValueError:
                print("Please choose valid values.")

        print("Please choose number of geodesics in each direction and the range of directions: \n")

        while True:
            try:
                N = int(input("N = "))
                range_ = float(input("range = "))
                if N > 0 and 0 <= range_ <=1:
                    break
                else: 
                    print("Invalid values.")

            except ValueError:
                print("Please choose valid values.")
        shadow_calc = ShadowCalculator(M, a)
        p2_shadow, p3_shadow = shadow_calc.compute_shadow(r_obs, theta_obs, phi_obs, N, range_)
        shadow_calc.plot_shadow(p3_shadow, p2_shadow)

    if mode == "d":
        print("Kerr Black Hole Shadow Simulator:\n \n")
        print("Please supply a valid observer position:\n")
        while True:
            try: 
                r_obs = float(input("r_obs = "))
                theta_obs = float(input("theta_obs (rad.) = "))
                phi_obs = float(input("phi_obs (rad.) = ")) 
                break
            except ValueError:
                print("Please enter valid numerical values.")
        
        print("Please enter mass and spin parameters: \n")

        while True:
            try:
                M = float(input("M = "))
                a = float(input("a = "))
                if 0 <= a <= M and M > 0:
                    break
                else: 
                    print("Invalid values.")

            except ValueError:
                print("Please choose valid values.")

        print("Please choose number of geodesics in each direction and the range of directions: \n")

        while True:
            try:
                N = int(input("N = "))
                range_ = float(input("range = "))
                if N > 0 and 0 <= range_ <=1:
                    break
                else: 
                    print("Invalid values.")

            except ValueError:
                print("Please choose valid values.")

        while True:
            try:
                filename = str(input("Filename: "))
                break
            except ValueError:
                print("Please choose a valid filename.")
            
        shadow_calc = ShadowCalculator(M, a)
        shadow_calc.generate_dataset(r_obs, theta_obs, phi_obs, N, range_, filename)
        
if __name__ == "__main__":
    main()