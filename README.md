# Projectile motion simulator

Launch a phone, a rock or a piano and follow its trajectory in real time. I built this Python and Pygame simulator for my A-level Computer Science project to explore how launch speed, angle and gravity affect flight.

| Earth · 9.81 m/s² | Mars · 3.71 m/s² |
| :---: | :---: |
| ![A piano in flight on Earth at a launch speed of 14.47 m/s](docs/earth.png) | ![The same launch angle on Mars at 8.90 m/s](docs/mars.png) |

**Why do both shots travel 20.76 m?** On low-gravity stages, the projectile could fly off screen. I scaled the launch speed with the square root of gravity. At the same slider positions, the ratio $v^2/g$ stays constant, so the arc keeps its shape while the flight takes longer on Mars. To compare stages at a fixed speed, match the displayed m/s reading.

## Run locally

Open PowerShell in the project folder. These commands use Python 3.13 on Windows.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe Main.py
```

1. Press **Play** and choose a stage. **Hypothetical** lets you set gravity from 0.1 to 50 m/s².
2. Drag the speed and angle sliders, then click the open scene to fire. Press **R** to reset before the next shot.
3. Use the pause button to stop mid-flight. **Esc** resumes from pause or returns from the simulation to stage selection.

The cannon icon opens projectile selection. Settings let you adjust sound effects and choose English, French or Spanish.

![Stage selection showing all ten choices](docs/stages.png)

## Check a launch

On a fresh start, choose **Earth** and leave the controls at **5 m/s** and **60°**. The predicted peak is **0.96 m**, the range is **2.21 m** and the flight lasts **0.88 s**.

The simulation resolves velocity into horizontal and vertical components and evaluates the position at elapsed time $t$.

$$
x(t) = v\cos(\theta)\,t, \qquad y(t) = v\sin(\theta)\,t - \tfrac{1}{2}gt^2
$$

I checked the trajectory against a [Desmos](https://www.desmos.com/calculator) plot and calculated the displayed values by hand. The model assumes constant gravity and no air resistance, so all three objects follow the same path for the same inputs.

[Project references and asset credits](CREDITS.md)
