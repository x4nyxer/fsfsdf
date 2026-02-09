from abstract_generator import AbstractGenerator


import numpy as np
import os
import pandas as pd


GENERATOR_PATH = './dataset'

class AerodynamicsGenerator(AbstractGenerator):
    def __init__(self):
        super()

        self.data = self.generate_data()

    def generate_data(self):
        n = self.params['n']
        manuvre_num = self.params['nm']
        delta = n // manuvre_num
        data = []
        for i in range(manuvre_num):
            start = delta * i + np.random.uniform(0, delta / 2)
            end = delta * (i + 1)
            
            data.append([int(start), int(end), np.random.uniform(-360, 360)])
        
        return data
    
    def generate(self):
        xe = self.generate_etalon()
        x = self.generate_noise(xe)

        return x, xe
    
    def generate_noise(self, xe):
        noise = np.random.normal(loc=0, scale=self.params['epsilon'], size=len(xe))
        return xe + noise
    
    def norm_deg(deg):
        while abs(deg) > 360:
            deg -= np.sign(deg) * 360
        return deg

    def deg_to_rad(deg):
        return deg * np.pi / 180

    def rad_to_deg(rad):
        return rad / np.pi * 180

    def angle(phi):
        return AerodynamicsGenerator.deg_to_rad(phi)

    def generate_etalon(self):
        data = self.data
        n = self.params['n']
        t = self.params['t']
        v = self.params['v']
        alpha = self.params['alpha']
        at = self.params['at']
        
        
        vxe = np.zeros(n)
        vye = np.zeros(n)
        vxe[0] = v * np.cos(AerodynamicsGenerator.deg_to_rad(alpha))
        vye[0] = v * np.sin(AerodynamicsGenerator.deg_to_rad(alpha))

        xe = np.zeros(n)
        ye = np.zeros(n)
        
        xe[0] = np.random.normal(loc=0.1)
        ye[0] = np.random.normal(loc=0.1)
        
        flag_m = False

        interval = 0
        i = 1
        
        if data[0][0] <= i:
            flag_m = True
        
        while i < n:
            if interval < len(data) and (i >= data[interval][0] and \
                                         i <= data[interval][1]):
                flag_m = True
            else:
                flag_m = False
                
            if flag_m and interval < len(data):
                #r = v * v / at
                _deg = data[interval][2]

                omega = at / v
                
                phi = 0
                
                alpha_start = alpha
                while phi < abs(_deg) and i < n and i <= data[interval][1]:
                    delta_phi = omega * t
                    phi += AerodynamicsGenerator.rad_to_deg(delta_phi)
                    
                    delta_alpha = np.sign(_deg) * \
                        AerodynamicsGenerator.rad_to_deg(delta_phi)
                    
                    if phi > abs(_deg):
                        alpha = np.sign(_deg) * abs(_deg - alpha_start)
                        alpha = AerodynamicsGenerator.norm_deg(alpha)
                    else:
                        alpha += delta_alpha
                        alpha = AerodynamicsGenerator.norm_deg(alpha)
                    
                    vxe[i] = v * np.cos(AerodynamicsGenerator.deg_to_rad(alpha))
                    vye[i] = v * np.sin(AerodynamicsGenerator.deg_to_rad(alpha))
                    
                    xe[i] = xe[i - 1] + vxe[i] * t
                    ye[i] = ye[i - 1] + vye[i] * t
                    i += 1
                i-=1
                data[interval][1] = i
                interval += 1
                
            else:
                vxe[i] = v * np.cos(AerodynamicsGenerator.deg_to_rad(alpha))
                vye[i] = v * np.sin(AerodynamicsGenerator.deg_to_rad(alpha))

                xe[i] = xe[i - 1] + vxe[i] * t
                ye[i] = ye[i - 1] + vye[i] * t

            i+=1

        return xe, vxe
    

if __name__ == '__main__':
    generator = AerodynamicsGenerator()
    generator.generate_dataset(3, flag_debug=True)