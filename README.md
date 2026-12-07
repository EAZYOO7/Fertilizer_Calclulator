# Fertilizer Calculator

## Project Overview

The Fertilizer Calculator is a Python-based application designed to calculate fertilizer application rates based on crop nutrient requirements and fertilizer nutrient concentrations.

The initial objective is to develop a practical tool that can assist agriculture students at agricultural colleges, starting with students at my own institution, in understanding and calculating fertilizer application rates.

The project also serves as an opportunity to explore the application of software development in agriculture, with a longer-term interest in agricultural automation, precision agriculture and controlled-environment farming.

## Current Functionality

The current version is a command-line application that allows users to:

- Select a nutrient requirement: Nitrogen (N), Phosphorus (P) or Potassium (K).
- Select an appropriate fertilizer from the available options.
- Calculate the required fertilizer application rate in kg/ha.
- For selected compound fertilizer calculations, estimate the amount of secondary nutrients supplied and the remaining nutrient requirement.

The calculator uses fertilizer nutrient concentrations and nutrient ratios to determine application rates.

The project is currently being developed and tested. Its calculations and supported fertilizer options will continue to be refined as development progresses.

## Intended Users

The initial target users are agriculture students, particularly students studying crop production and soil fertility.

The intention is to provide an accessible learning and calculation tool that can help students apply their theoretical understanding of fertilizer recommendations to practical calculations.

In the future, the application could also be adapted for use by agricultural practitioners and other users who require assistance with nutrient management calculations.

## Future Applications

### Hydroponics and Nutrient Management

One of the longer-term objectives is to investigate how the calculator's nutrient calculation functionality could contribute to a hydroponic production system.

Hydroponic systems require careful nutrient management, including the calculation and adjustment of nutrient concentrations in the water supplied to plants.

The calculator could potentially form part of a larger nutrient management engine responsible for calculating nutrient requirements, managing nutrient solutions and supporting automated dosing.

### Greenhouse Automation

Another area of interest is the integration of software and Internet of Things (IoT) technologies in greenhouse production.

Future development could explore the relationship between nutrient management and environmental monitoring systems, including sensors and automated control of irrigation, temperature, humidity and other growing conditions.

These applications are exploratory goals and will require further agricultural and technical research.

## Development Philosophy and Modularity

An important design objective is to develop the program using a modular approach.

The intention is to create independent, reusable components that perform specific calculations or tasks. These components should be capable of being incorporated into other applications, with adjustments where necessary.

For example, nutrient calculation functions developed for this project could potentially be reused in a hydroponic nutrient management system or other agricultural software.

The long-term aim is therefore not simply to create a standalone fertilizer calculator, but to develop a collection of reusable software components that can contribute to larger agricultural technology projects.

## Technologies

- Python
- Git and GitHub
- Flask (planned for the web-based interface)
- HTML and CSS (planned for the web-based interface)

Further technologies, including IoT hardware, sensors and embedded systems, may be explored as the project develops.

## Development Status

The project is currently in its early development stage.

The command-line calculator is the initial implementation. Development will progress towards a web-based graphical interface, followed by improvements to the program's modular structure, functionality and potential integration with agricultural technologies.

## Project Vision

To explore how practical software development, agricultural knowledge and emerging technologies can be combined to create accessible tools and innovative solutions for the agricultural industry.
