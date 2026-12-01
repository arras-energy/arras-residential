# `residential` data model

Classes of the `residential` module and their published properties, generated from `DATAMODEL.json` by `.github/datamodel.py`; don't edit this file, run `python3 .github/datamodel.py` instead.

Members are `type name [unit]`; an `object` property shows the class it refers to as `object~class~` when it refers to one class. Solid arrows are published inheritance (gridlabd `PT_INHERIT`): the class has its parent's properties. Dotted arrows are `object` properties that refer to another class of the module shown in the same diagram, labeled with the names of those properties. A parent class shown without members is drawn in full in another diagram. `DATAMODEL.json` has the keywords, flags, defaults, and descriptions.

## Overview

All the classes, with inheritance and references, without their members.

```mermaid
classDiagram
    direction LR
    class residential_enduse
    class appliance
    class house
    class waterheater
    class lights
    class refrigerator
    class clotheswasher
    class dishwasher
    class occupantload
    class plugload
    class microwave
    class range
    class freezer
    class dryer
    class evcharger
    class ZIPload
    class thermal_storage
    class evcharger_det
    class rbsa
    residential_enduse <|-- appliance
    residential_enduse <|-- house
    residential_enduse <|-- waterheater
    residential_enduse <|-- lights
    residential_enduse <|-- refrigerator
    residential_enduse <|-- clotheswasher
    residential_enduse <|-- dishwasher
    residential_enduse <|-- occupantload
    residential_enduse <|-- plugload
    residential_enduse <|-- microwave
    residential_enduse <|-- range
    residential_enduse <|-- freezer
    residential_enduse <|-- dryer
    residential_enduse <|-- evcharger
    residential_enduse <|-- ZIPload
    residential_enduse <|-- thermal_storage
    residential_enduse <|-- evcharger_det
```

## Classes

The classes with their published properties.

```mermaid
classDiagram
    direction LR
    class residential_enduse {
        loadshape shape
        enduse load
        complex energy [kVAh]
        complex power [kVA]
        complex peak_demand [kVA]
        double heatgain [Btu/h]
        double cumulative_heatgain [Btu]
        double heatgain_fraction [pu]
        double current_fraction [pu]
        double impedance_fraction [pu]
        double power_fraction [pu]
        double power_factor
        complex constant_power [kVA]
        complex constant_current [kVA]
        complex constant_admittance [kVA]
        double voltage_factor [pu]
        double breaker_amps [A]
        set configuration
        enumeration override
        enumeration power_state
    }
    class appliance {
        complex_array powers
        complex_array impedances
        complex_array currents
        double_array durations
        double_array transitions
        double_array heatgains
    }
    class house {
        object~climate.climate~ weather
        double floor_area [sf]
        double gross_wall_area [sf]
        double ceiling_height [ft]
        double aspect_ratio
        double envelope_UA [Btu/degF/h]
        double window_wall_ratio
        double number_of_doors
        double exterior_wall_fraction
        double interior_exterior_wall_ratio
        double exterior_ceiling_fraction
        double exterior_floor_fraction
        double window_shading
        double window_exterior_transmission_coefficient
        double solar_heatgain_factor
        double airchange_per_hour [unit/h]
        double airchange_UA [Btu/degF/h]
        double UA [Btu/degF/h]
        double internal_gain [Btu/h]
        double solar_gain [Btu/h]
        double incident_solar_radiation [Btu/h/sf]
        double heat_cool_gain [Btu/h]
        set include_solar_quadrant
        double horizontal_diffuse_solar_radiation [Btu/h/sf]
        double north_incident_solar_radiation [Btu/h/sf]
        double northwest_incident_solar_radiation [Btu/h/sf]
        double west_incident_solar_radiation [Btu/h/sf]
        double southwest_incident_solar_radiation [Btu/h/sf]
        double south_incident_solar_radiation [Btu/h/sf]
        double southeast_incident_solar_radiation [Btu/h/sf]
        double east_incident_solar_radiation [Btu/h/sf]
        double northeast_incident_solar_radiation [Btu/h/sf]
        enumeration heating_cop_curve
        enumeration heating_cap_curve
        enumeration cooling_cop_curve
        enumeration cooling_cap_curve
        bool use_latent_heat
        bool include_fan_heatgain
        double thermostat_deadband [degF]
        double dlc_offset [degF]
        int16 thermostat_cycle_time
        int16 thermostat_off_cycle_time
        int16 thermostat_on_cycle_time
        timestamp thermostat_last_cycle_time
        double heating_setpoint [degF]
        double cooling_setpoint [degF]
        double design_heating_setpoint [degF]
        double design_cooling_setpoint [degF]
        double over_sizing_factor
        bool simulate_window_openings
        double is_window_open
        double window_low_temperature_cutoff [degF]
        double window_high_temperature_cutoff [degF]
        double window_quadratic_coefficient
        double window_linear_coefficient
        double window_constant_coefficient
        double window_temperature_delta
        double design_heating_capacity [Btu/h]
        double design_cooling_capacity [Btu/h]
        double cooling_design_temperature [degF]
        double heating_design_temperature [degF]
        double design_peak_solar [Btu/h/sf]
        double design_internal_gains [Btu/h]
        double air_heat_fraction [pu]
        double mass_solar_gain_fraction [pu]
        double mass_internal_gain_fraction [pu]
        double auxiliary_heat_capacity [Btu/h]
        double aux_heat_deadband [degF]
        double aux_heat_temperature_lockout [degF]
        double aux_heat_time_delay [s]
        double cooling_supply_air_temp [degF]
        double heating_supply_air_temp [degF]
        double duct_pressure_drop [inH2O]
        double fan_design_power [W]
        double fan_low_power_fraction [pu]
        double fan_power [kW]
        double fan_design_airflow [cfm]
        double fan_impedance_fraction [pu]
        double fan_power_fraction [pu]
        double fan_current_fraction [pu]
        double fan_power_factor [pu]
        double heating_demand [kW]
        double cooling_demand [kW]
        double heating_COP [pu]
        double cooling_COP [pu]
        double air_temperature [degF]
        double outdoor_temperature [degF]
        double outdoor_rh [%]
        double mass_heat_capacity [Btu/degF]
        double mass_heat_coeff [Btu/degF/h]
        double mass_temperature [degF]
        double air_volume [cf]
        double air_mass [lb]
        double air_heat_capacity [Btu/degF]
        double latent_load_fraction [pu]
        double total_thermal_mass_per_floor_area [Btu/degF/sf]
        double interior_surface_heat_transfer_coeff [Btu/h/degF/sf]
        double number_of_stories
        double is_AUX_on
        double is_HEAT_on
        double is_COOL_on
        double thermal_storage_present
        double thermal_storage_in_use
        enumeration thermostat_mode
        set system_type
        set auxiliary_strategy
        enumeration system_mode
        enumeration last_system_mode
        enumeration heating_system_type
        enumeration cooling_system_type
        enumeration auxiliary_system_type
        enumeration fan_type
        enumeration thermal_integrity_level
        enumeration glass_type
        enumeration window_frame
        enumeration glazing_treatment
        enumeration glazing_layers
        enumeration motor_model
        enumeration motor_efficiency
        int64 last_mode_timer
        double hvac_motor_efficiency [unit]
        double hvac_motor_loss_power_factor [unit]
        double Rroof [degF*sf*h/Btu]
        double Rwall [degF*sf*h/Btu]
        double Rfloor [degF*sf*h/Btu]
        double Rwindows [degF*sf*h/Btu]
        double Rdoors [degF*sf*h/Btu]
        double hvac_breaker_rating [A]
        double hvac_power_factor [unit]
        double hvac_load [kW]
        double last_heating_load [kW]
        double last_cooling_load [kW]
        complex hvac_power [kVA]
        double total_load [kW]
        enduse panel
        complex panel.energy [kVAh]
        complex panel.power [kVA]
        complex panel.peak_demand [kVA]
        double panel.heatgain [Btu/h]
        double panel.cumulative_heatgain [Btu]
        double panel.heatgain_fraction [pu]
        double panel.current_fraction [pu]
        double panel.impedance_fraction [pu]
        double panel.power_fraction [pu]
        double panel.power_factor
        complex panel.constant_power [kVA]
        complex panel.constant_current [kVA]
        complex panel.constant_admittance [kVA]
        double panel.voltage_factor [pu]
        double panel.breaker_amps [A]
        set panel.configuration
        double design_internal_gain_density [W/sf]
        bool compressor_on
        int64 compressor_count
        timestamp hvac_last_on
        timestamp hvac_last_off
        double hvac_period_length [s]
        double hvac_duty_cycle
        double sump_state [pu]
        double sump_power [W]
        double sump_rate [pu/min]
        enumeration sump_status
        enumeration curtailment
        double a
        double b
        double c
        double d
        double c1
        double c2
        double A3
        double A4
        double k1
        double k2
        double r1
        double r2
        double Teq
        double Tevent
        double Qi
        double Qa
        double Qm
        double Qh
        double Qlatent
        double dTair
        double adj_cooling_cap
        double adj_heating_cap
        double adj_cooling_cop
        double adj_heating_cop
        enumeration thermostat_control
        char1024 gas_enduses
        method circuit
        double load_power_fraction
        double load_impedance_fraction
        double load_current_fraction
    }
    class waterheater {
        double tank_volume [gal]
        double tank_UA [Btu*h/degF]
        double tank_diameter [ft]
        double tank_height [ft]
        double water_demand [gpm]
        double heating_element_capacity [kW]
        double inlet_water_temperature [degF]
        enumeration waterheater_model
        enumeration heat_mode
        enumeration location
        double tank_setpoint [degF]
        double thermostat_deadband [degF]
        double temperature [degF]
        double height [ft]
        complex demand [kVA]
        double actual_load [kW]
        double previous_load [kW]
        complex actual_power [kVA]
        double is_waterheater_on
        double gas_fan_power [kW]
        double gas_standby_power [kW]
        double heat_pump_coefficient_of_performance [Btu/kWh]
        double Tcontrol [degF]
        enumeration current_tank_status
        double dr_signal
        double COP
        double operating_mode
        double fortran_sim_time [s]
        double waterheater_power [kW]
        enumeration load_state
        double actual_voltage
        double nominal_voltage
        enumeration re_override
    }
    class lights {
        enumeration type
        enumeration placement
        double installed_power [kW]
        double power_density [W/sf]
        double curtailment [pu]
        double demand [pu]
        complex actual_power [kVA]
    }
    class refrigerator {
        double size [cf]
        double rated_capacity [Btu/h]
        double temperature [degF]
        double setpoint [degF]
        double deadband [degF]
        double cycle_time [s]
        double output
        double event_temp
        double UA [Btu/degF/h]
        double compressor_off_normal_energy
        double compressor_off_normal_power [W]
        double compressor_on_normal_energy
        double compressor_on_normal_power [W]
        double defrost_energy
        double defrost_power [W]
        double icemaking_energy
        double icemaking_power [W]
        double ice_making_probability
        int32 FF_Door_Openings
        int32 door_opening_energy
        int32 door_opening_power
        double DO_Thershold
        double dr_mode_double
        double energy_needed
        double energy_used
        double refrigerator_power
        bool icemaker_running
        int32 check_DO
        bool is_240
        double defrostDelayed
        bool long_compressor_cycle_due
        double long_compressor_cycle_time
        double long_compressor_cycle_power
        double long_compressor_cycle_energy
        double long_compressor_cycle_threshold
        enumeration defrost_criterion
        bool run_defrost
        double door_opening_criterion
        double compressor_defrost_time
        double delay_defrost_time
        int32 daily_door_opening
        enumeration state
    }
    class clotheswasher {
        double motor_power [kW]
        double circuit_split
        double queue [unit]
        double demand [unit/day]
        complex energy_meter [kWh]
        double stall_voltage [V]
        double start_voltage [V]
        double clothesWasherPower
        complex stall_impedance [Ohm]
        double trip_delay [s]
        double reset_delay [s]
        double Is_on
        double normal_perc
        double perm_press_perc
        double NORMAL_PREWASH_POWER
        double NORMAL_WASH_POWER
        double NORMAL_SPIN_LOW_POWER
        double NORMAL_SPIN_MEDIUM_POWER
        double NORMAL_SPIN_HIGH_POWER
        double NORMAL_SMALLWASH_POWER
        double NORMAL_PREWASH_ENERGY
        double NORMAL_WASH_ENERGY
        double NORMAL_SPIN_LOW_ENERGY
        double NORMAL_SPIN_MEDIUM_ENERGY
        double NORMAL_SPIN_HIGH_ENERGY
        double NORMAL_SMALLWASH_ENERGY
        double PERMPRESS_PREWASH_POWER
        double PERMPRESS_WASH_POWER
        double PERMPRESS_SPIN_LOW_POWER
        double PERMPRESS_SPIN_MEDIUM_POWER
        double PERMPRESS_SPIN_HIGH_POWER
        double PERMPRESS_SMALLWASH_POWER
        double PERMPRESS_PREWASH_ENERGY
        double PERMPRESS_WASH_ENERGY
        double PERMPRESS_SPIN_LOW_ENERGY
        double PERMPRESS_SPIN_MEDIUM_ENERGY
        double PERMPRESS_SPIN_HIGH_ENERGY
        double PERMPRESS_SMALLWASH_ENERGY
        double GENTLE_PREWASH_POWER
        double GENTLE_WASH_POWER
        double GENTLE_SPIN_LOW_POWER
        double GENTLE_SPIN_MEDIUM_POWER
        double GENTLE_SPIN_HIGH_POWER
        double GENTLE_SMALLWASH_POWER
        double GENTLE_PREWASH_ENERGY
        double GENTLE_WASH_ENERGY
        double GENTLE_SPIN_LOW_ENERGY
        double GENTLE_SPIN_MEDIUM_ENERGY
        double GENTLE_SPIN_HIGH_ENERGY
        double GENTLE_SMALLWASH_ENERGY
        double queue_min [unit]
        double queue_max [unit]
        double clotheswasher_run_prob
        enumeration state
        enumeration spin_mode
        enumeration wash_mode
    }
    class dishwasher {
        double control_power [W]
        double dishwasher_coil_power_1 [W]
        double dishwasher_coil_power_2 [W]
        double dishwasher_coil_power_3 [W]
        double motor_power [W]
        double circuit_split
        double queue [unit]
        double stall_voltage [V]
        double start_voltage [V]
        complex stall_impedance [Ohm]
        double trip_delay [s]
        double reset_delay [s]
        double total_power [W]
        enumeration state
        double energy_baseline [kWh]
        double energy_used [kWh]
        bool control_check1
        bool control_check2
        bool control_check3
        bool control_check4
        bool control_check5
        bool control_check6
        bool control_check7
        bool control_check8
        bool control_check9
        bool control_check10
        bool control_check11
        bool control_check12
        bool control_check_temp
        bool motor_only_check1
        bool motor_only_check2
        bool motor_only_check3
        bool motor_only_check4
        bool motor_only_check5
        bool motor_only_check6
        bool motor_only_check7
        bool motor_only_check8
        bool motor_only_check9
        bool motor_only_temp1
        bool motor_only_temp2
        bool motor_coil_only_check1
        bool motor_coil_only_check2
        bool heateddry_check1
        bool heateddry_check2
        bool coil_only_check1
        bool coil_only_check2
        bool coil_only_check3
        bool Heateddry_option_check
        double queue_min [unit]
        double queue_max [unit]
        double pulse_interval_1 [s]
        double pulse_interval_2 [s]
        double pulse_interval_3 [s]
        double pulse_interval_4 [s]
        double pulse_interval_5 [s]
        double pulse_interval_6 [s]
        double pulse_interval_7 [s]
        double pulse_interval_8 [s]
        double pulse_interval_9 [s]
        double pulse_interval_10 [s]
        double pulse_interval_11 [s]
        double pulse_interval_12 [s]
        double pulse_interval_13 [s]
        double pulse_interval_14 [s]
        double pulse_interval_15 [s]
        double pulse_interval_16 [s]
        double pulse_interval_17 [s]
        double pulse_interval_18 [s]
        double pulse_interval_19 [s]
        double dishwasher_run_prob
        double energy_needed [kWh]
        double dishwasher_demand [kWh]
        double daily_dishwasher_demand [kWh]
        double actual_dishwasher_demand [kWh]
        double motor_on_off
        double motor_coil_on_off
        bool is_240
    }
    class occupantload {
        int32 number_of_occupants
        double occupancy_fraction [unit]
        double heatgain_per_person [Btu/h]
    }
    class plugload {
        double circuit_split
        double demand [unit]
        double installed_power [kW]
        complex actual_power [kVA]
    }
    class microwave {
        double installed_power [kW]
        double standby_power [kW]
        double circuit_split
        enumeration state
        double cycle_length [s]
        double runtime [s]
        double state_time [s]
    }
    class range {
        double oven_volume [gal]
        double oven_UA [Btu/degF/h]
        double oven_diameter [ft]
        double oven_demand [gpm]
        double heating_element_capacity [kW]
        double inlet_food_temperature [degF]
        enumeration heat_mode
        enumeration location
        double oven_setpoint [degF]
        double thermostat_deadband [degF]
        double temperature [degF]
        double height [ft]
        double food_density
        double specificheat_food
        double queue_cooktop [unit]
        double queue_oven [unit]
        double queue_min [unit]
        double queue_max [unit]
        double time_cooktop_operation
        double time_cooktop_setting
        double cooktop_run_prob
        double oven_run_prob
        double cooktop_coil_setting_1 [kW]
        double cooktop_coil_setting_2 [kW]
        double cooktop_coil_setting_3 [kW]
        double total_power_oven [kW]
        double total_power_cooktop [kW]
        double total_power_range [kW]
        double demand_cooktop [unit/day]
        double demand_oven [unit/day]
        double stall_voltage [V]
        double start_voltage [V]
        complex stall_impedance [Ohm]
        double trip_delay [s]
        double reset_delay [s]
        double time_oven_operation [s]
        double time_oven_setting [s]
        enumeration state_cooktop
        double cooktop_energy_baseline [kWh]
        double cooktop_energy_used
        double Toff
        double Ton
        double cooktop_interval_setting_1 [s]
        double cooktop_interval_setting_2 [s]
        double cooktop_interval_setting_3 [s]
        double cooktop_energy_needed [kWh]
        bool heat_needed
        bool oven_check
        bool remainon
        bool cooktop_check
        double actual_load [kW]
        double previous_load [kW]
        complex actual_power [kVA]
        double is_range_on
    }
    class freezer {
        double size [cf]
        double rated_capacity [Btu/h]
        double temperature [degF]
        double setpoint [degF]
        double deadband [degF]
        timestamp next_time
        double output
        double event_temp
        double UA [Btu/degF/h]
        enumeration state
    }
    class dryer {
        double motor_power [W]
        double dryer_coil_power [W]
        double controls_power [W]
        double circuit_split
        double queue [unit]
        double queue_min [unit]
        double queue_max [unit]
        double stall_voltage [V]
        double start_voltage [V]
        complex stall_impedance [Ohm]
        double trip_delay [s]
        double reset_delay [s]
        double total_power [W]
        enumeration state
        double energy_baseline [kWh]
        double energy_used [kWh]
        double next_t
        bool control_check
        bool motor_only_check1
        bool motor_only_check2
        bool motor_only_check3
        bool motor_only_check4
        bool motor_only_check5
        bool motor_only_check6
        bool dryer_on
        bool dryer_ready
        bool dryer_check
        bool motor_coil_only_check1
        bool motor_coil_only_check2
        bool motor_coil_only_check3
        bool motor_coil_only_check4
        bool motor_coil_only_check5
        bool motor_coil_only_check6
        double dryer_run_prob
        double dryer_turn_on
        double pulse_interval_1 [s]
        double pulse_interval_2 [s]
        double pulse_interval_3 [s]
        double pulse_interval_4 [s]
        double pulse_interval_5 [s]
        double pulse_interval_6 [s]
        double pulse_interval_7 [s]
        double energy_needed [kWh]
        double daily_dryer_demand [kWh]
        double actual_dryer_demand [kWh]
        double motor_on_off
        double motor_coil_on_off
        bool is_240
    }
    class evcharger {
        enumeration charger_type
        enumeration vehicle_type
        enumeration state
        double p_go_home [unit/h]
        double p_go_work [unit/h]
        double work_dist [mile]
        double capacity [kWh]
        double charge [unit]
        bool charge_at_work
        double charge_throttle [unit]
        double charger_efficiency [unit]
        double power_train_efficiency [mile/kWh]
        double mileage_classification [mile]
        char1024 demand_profile
    }
    class ZIPload {
        double heat_fraction
        double base_power [kW]
        double power_pf
        double current_pf
        double impedance_pf
        bool is_240
        double breaker_val [A]
        complex actual_power [kVA]
        double multiplier
        bool heatgain_only
        bool demand_response_mode
        int16 number_of_devices
        int16 thermostatic_control_range
        double number_of_devices_off
        double number_of_devices_on
        double rate_of_cooling [K/h]
        double rate_of_heating [K/h]
        int16 temperature
        double phi
        double demand_rate [1/h]
        double nominal_power
        double duty_cycle [pu]
        double recovery_duty_cycle [pu]
        double period [h]
        double phase [pu]
    }
    class thermal_storage {
        double total_capacity [Btu]
        double stored_capacity [Btu]
        double recharge_power [kW]
        double discharge_power [kW]
        double recharge_pf
        double discharge_pf
        enumeration discharge_schedule_type
        enumeration recharge_schedule_type
        double recharge_time
        double discharge_time
        double discharge_rate [Btu/h]
        double SOC [%]
        double k [W/m/K]
    }
    class evcharger_det {
        double charge_rate [W]
        double variation_mean [s]
        double variation_std_dev [s]
        double variation_trip_mean [mile]
        double variation_trip_std_dev [mile]
        double mileage_classification [mile]
        bool work_charging_available
        char1024 data_file
        int32 vehicle_index
        enumeration vehicle_location
        double travel_distance [mile]
        double arrival_at_work
        double duration_at_work [s]
        double arrival_at_home
        double duration_at_home [s]
        double battery_capacity [kWh]
        double battery_SOC [%]
        double battery_size [kWh]
        double mileage_efficiency [mile/kWh]
        double maximum_charge_rate [W]
        double charging_efficiency [unit]
    }
    class rbsa {
        double floor_area [sf]
        method filename
        method composition
        double total_real_power [W]
        double total_reactive_power [W]
        complex total_power_A [W]
        complex total_power_B [W]
        complex total_power_C [W]
        object~climate.climate~ weather
        object tariff
    }
    residential_enduse <|-- appliance
    residential_enduse <|-- house
    residential_enduse <|-- waterheater
    residential_enduse <|-- lights
    residential_enduse <|-- refrigerator
    residential_enduse <|-- clotheswasher
    residential_enduse <|-- dishwasher
    residential_enduse <|-- occupantload
    residential_enduse <|-- plugload
    residential_enduse <|-- microwave
    residential_enduse <|-- range
    residential_enduse <|-- freezer
    residential_enduse <|-- dryer
    residential_enduse <|-- evcharger
    residential_enduse <|-- ZIPload
    residential_enduse <|-- thermal_storage
    residential_enduse <|-- evcharger_det
```
