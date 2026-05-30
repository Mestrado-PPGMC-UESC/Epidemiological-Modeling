# Project 1 - Epidemiological Modeling

This project presents the study and computational simulation of the SIS epidemiological model. The objective is to compare the nonlinear SIS model with its linearized versions around the equilibrium points, analyzing the influence of the linearization point and the numerical integration step.

## Project description

The SIS model divides the population into two compartments:

- `S(t)`: susceptible population;
- `I(t)`: infected population.

The model assumes that infected individuals return to the susceptible class after recovery, without permanent immunity. The total population is considered constant and normalized as:

```text
S(t) + I(t) = N
```

The nonlinear continuous-time model is given by:

```text
dS/dt = -alpha*S*I + beta*I + gamma*N - gamma*S
dI/dt =  alpha*S*I - beta*I - gamma*I
```

where:

- `alpha`: infection rate;
- `beta`: recovery rate;
- `gamma`: birth and death rate;
- `N`: total population.

## Project structure

```text
Project1/
├── code/
│   ├── main.py
│   ├── config.py
│   ├── ModeloSIS.py
│   ├── ModeloSISNaoLinear.py
│   ├── ModeloSISPontoEstavel.py
│   ├── ModeloSISPontoInstavel.py
│   ├── simulacao.py
│   ├── metrics.py
│   └── Makefile
│
├── report/
│   └── Relatorio_Projeto_1__Modelagem_Epidemiologica.pdf
│
└── README.md
```

## Implemented models

The project contains three main model implementations.

### Nonlinear SIS model

Implemented in:

```text
ModeloSISNaoLinear.py
```

This model simulates the original nonlinear SIS system using the explicit Euler method.

### Linearized model around the stable equilibrium point

Implemented in:

```text
ModeloSISPontoEstavel.py
```

This model represents the linearization of the SIS system around the endemic equilibrium point:

```text
P2 = ((beta + gamma)/alpha, N - (beta + gamma)/alpha)
```

For the parameters used in this project:

```text
P2 ≈ (0.1588, 0.8412)
```

### Linearized model around the unstable equilibrium point

Implemented in:

```text
ModeloSISPontoInstavel.py
```

This model represents the linearization around the disease-free equilibrium point:

```text
P1 = (N, 0)
```

For the parameters used in this project:

```text
P1 = (1, 0)
```

## Configuration

The simulation parameters are defined in:

```text
config.py
```

Current configuration:

```python
ALPHA = 0.9
BETA = 0.1429
GAMMA = 0.0

N = 1.0

S0 = 0.9
I0 = 0.1

PASSO_TEMPO = 0.00001
TEMPO_TOTAL = 6
```

## How to run

First, access the project code directory:

```bash
cd Projects/Project1/code
```

Then run the simulation using the Makefile:

```bash
make run
```

This command executes:

```bash
python main.py
```

## Available Make commands

The project includes a `Makefile` with the following commands:

```makefile
PYTHON = python

run:
	$(PYTHON) main.py

clean:
	del /Q __pycache__ 2>nul || exit 0
	del /Q *.pyc 2>nul || exit 0

anim:
	python animacao_h.py
```

### Run the main simulation

```bash
make run
```

Runs the main SIS model simulation.

### Clean temporary files

```bash
make clean
```

Removes Python cache files generated during execution.

### Run the animation script

```bash
make anim
```

Runs the animation script `animacao_h.py`, when available.

## Dependencies

The project uses:

```text
numpy
matplotlib
```

To install the dependencies:

```bash
pip install numpy matplotlib
```

## Output

The simulation generates graphical comparisons between:

- the nonlinear SIS model;
- the linearized model around the stable equilibrium point;
- the linearized model around the unstable equilibrium point.

The following plots are generated:

1. infected population over time;
2. susceptible population over time;
3. error between the nonlinear model and the linearized models.

The project also calculates the NRMSE between the nonlinear model and each linearized approximation.

## Error metric

The error is evaluated using the Normalized Root Mean Square Error:

```text
NRMSE = RMSE / mean(abs(reference))
```

where the nonlinear SIS model is used as the reference solution.

## Expected results

For the configuration with:

```text
PASSO_TEMPO = 0.00001
TEMPO_TOTAL = 6
```

the expected results are approximately:

```text
Linearized stable point:
NRMSE infected:    52.70%
NRMSE susceptible: 45.05%

Linearized unstable point:
NRMSE infected:    582.75%
NRMSE susceptible: 498.22%
```

These results show that the linearization around the stable equilibrium point provides a better approximation of the nonlinear SIS dynamics. The linearization around the unstable equilibrium point diverges rapidly from the nonlinear model, producing significantly larger errors.

## Notes

The numerical simulations are performed using the explicit Euler method. Therefore, the integration step directly influences the quality of the numerical approximation. Smaller time steps preserve the continuous-time behavior more accurately, while larger time steps may introduce numerical distortions and unrealistic epidemiological results.
