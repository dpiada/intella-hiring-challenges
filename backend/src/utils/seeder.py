from datetime import datetime, timedelta
import random
import logging

from src.logger_config import setup_logging
from src.database import SessionLocal
from src.models.satellite import Satellite
from src.models.status import Status
from src.models.unit import Unit
from src.models.parameter import Parameter
from src.models.telemetry_data import TelemetryData


session = SessionLocal()


def seed_status():
    statuses = [
        Status(id=1, value="REACHABLE"),
        Status(id=2, value="UNREACHABLE"),
        Status(id=3, value="UNKNOWN"),
        Status(id=4, value="DEACTIVATED"),
    ]
    session.add_all(statuses)
    session.commit()


def seed_satellites():
    satellites = [
        Satellite(
            id=1,
            name="SAT-ALPHA-1",
            launch_date=datetime(2022, 3, 15, 10, 30),
            status_id=1,
        ),
        Satellite(
            id=2,
            name="SAT-BETA-2",
            launch_date=datetime(2021, 8, 22, 14, 45),
            status_id=1,
        ),
        Satellite(
            id=3,
            name="SAT-GAMMA-3",
            launch_date=datetime(2023, 1, 10, 8, 15),
            status_id=2,
        ),
        Satellite(
            id=4,
            name="SAT-DELTA-4",
            launch_date=datetime(2020, 11, 5, 16, 20),
            status_id=1,
        ),
        Satellite(
            id=5,
            name="SAT-EPSILON-5",
            launch_date=datetime(2023, 6, 18, 12, 0),
            status_id=3,
        ),
        Satellite(
            id=6,
            name="SAT-ZETA-6",
            launch_date=datetime(2022, 9, 30, 9, 45),
            status_id=1,
        ),
    ]
    session.add_all(satellites)
    session.commit()


def seed_units():
    units = [
        # SAT-ALPHA-1 units
        Unit(
            id=1,
            name="SAT-ALPHA-1-PWR",
            description="Power Management Unit",
            satellite_id=1,
        ),
        Unit(
            id=2,
            name="SAT-ALPHA-1-THERM",
            description="Thermal Control Unit",
            satellite_id=1,
        ),
        Unit(
            id=3,
            name="SAT-ALPHA-1-COMM",
            description="Communications Unit",
            satellite_id=1,
        ),
        # SAT-BETA-2 units
        Unit(
            id=4,
            name="SAT-BETA-2-PWR",
            description="Power Management Unit",
            satellite_id=2,
        ),
        Unit(
            id=5,
            name="SAT-BETA-2-THERM",
            description="Thermal Control Unit",
            satellite_id=2,
        ),
        Unit(
            id=6,
            name="SAT-BETA-2-COMM",
            description="Communications Unit",
            satellite_id=2,
        ),
        # SAT-GAMMA-3 units
        Unit(
            id=7,
            name="SAT-GAMMA-3-PWR",
            description="Power Management Unit",
            satellite_id=3,
        ),
        Unit(
            id=8,
            name="SAT-GAMMA-3-THERM",
            description="Thermal Control Unit",
            satellite_id=3,
        ),
        Unit(
            id=9,
            name="SAT-GAMMA-3-COMM",
            description="Communications Unit",
            satellite_id=3,
        ),
        # SAT-DELTA-4 units
        Unit(
            id=10,
            name="SAT-DELTA-4-PWR",
            description="Power Management Unit",
            satellite_id=4,
        ),
        Unit(
            id=11,
            name="SAT-DELTA-4-THERM",
            description="Thermal Control Unit",
            satellite_id=4,
        ),
        Unit(
            id=12,
            name="SAT-DELTA-4-COMM",
            description="Communications Unit",
            satellite_id=4,
        ),
        # SAT-EPSILON-5 units
        Unit(
            id=13,
            name="SAT-EPSILON-5-PWR",
            description="Power Management Unit",
            satellite_id=5,
        ),
        Unit(
            id=14,
            name="SAT-EPSILON-5-THERM",
            description="Thermal Control Unit",
            satellite_id=5,
        ),
        Unit(
            id=15,
            name="SAT-EPSILON-5-COMM",
            description="Communications Unit",
            satellite_id=5,
        ),
        # SAT-ZETA-6 units
        Unit(
            id=16,
            name="SAT-ZETA-6-PWR",
            description="Power Management Unit",
            satellite_id=6,
        ),
        Unit(
            id=17,
            name="SAT-ZETA-6-THERM",
            description="Thermal Control Unit",
            satellite_id=6,
        ),
        Unit(
            id=18,
            name="SAT-ZETA-6-COMM",
            description="Communications Unit",
            satellite_id=6,
        ),
    ]
    session.add_all(units)
    session.commit()


def seed_parameters():

    parameters = [
        # SAT-ALPHA-1 parameters
        Parameter(
            id=1,
            name="SAT-ALPHA-1_voltage",
            unit_of_measurement="V",
            parameter_type="electrical",
            unit_id=1,
        ),
        Parameter(
            id=2,
            name="SAT-ALPHA-1_battery_level",
            unit_of_measurement="%",
            parameter_type="power",
            unit_id=1,
        ),
        Parameter(
            id=3,
            name="SAT-ALPHA-1_temperature",
            unit_of_measurement="°C",
            parameter_type="thermal",
            unit_id=2,
        ),
        Parameter(
            id=4,
            name="SAT-ALPHA-1_pressure",
            unit_of_measurement="bar",
            parameter_type="pressure",
            unit_id=2,
        ),
        Parameter(
            id=5,
            name="SAT-ALPHA-1_signal_strength",
            unit_of_measurement="dBm",
            parameter_type="signal",
            unit_id=3,
        ),
        # SAT-BETA-2 parameters
        Parameter(
            id=6,
            name="SAT-BETA-2_voltage",
            unit_of_measurement="V",
            parameter_type="electrical",
            unit_id=4,
        ),
        Parameter(
            id=7,
            name="SAT-BETA-2_battery_level",
            unit_of_measurement="%",
            parameter_type="power",
            unit_id=4,
        ),
        Parameter(
            id=8,
            name="SAT-BETA-2_temperature",
            unit_of_measurement="°C",
            parameter_type="thermal",
            unit_id=5,
        ),
        Parameter(
            id=9,
            name="SAT-BETA-2_pressure",
            unit_of_measurement="bar",
            parameter_type="pressure",
            unit_id=5,
        ),
        Parameter(
            id=10,
            name="SAT-BETA-2_signal_strength",
            unit_of_measurement="dBm",
            parameter_type="signal",
            unit_id=6,
        ),
        # SAT-GAMMA-3 parameters
        Parameter(
            id=11,
            name="SAT-GAMMA-3_voltage",
            unit_of_measurement="V",
            parameter_type="electrical",
            unit_id=7,
        ),
        Parameter(
            id=12,
            name="SAT-GAMMA-3_battery_level",
            unit_of_measurement="%",
            parameter_type="power",
            unit_id=7,
        ),
        Parameter(
            id=13,
            name="SAT-GAMMA-3_temperature",
            unit_of_measurement="°C",
            parameter_type="thermal",
            unit_id=8,
        ),
        Parameter(
            id=14,
            name="SAT-GAMMA-3_pressure",
            unit_of_measurement="bar",
            parameter_type="pressure",
            unit_id=8,
        ),
        Parameter(
            id=15,
            name="SAT-GAMMA-3_signal_strength",
            unit_of_measurement="dBm",
            parameter_type="signal",
            unit_id=9,
        ),
        # SAT-DELTA-4 parameters
        Parameter(
            id=16,
            name="SAT-DELTA-4_voltage",
            unit_of_measurement="V",
            parameter_type="electrical",
            unit_id=10,
        ),
        Parameter(
            id=17,
            name="SAT-DELTA-4_battery_level",
            unit_of_measurement="%",
            parameter_type="power",
            unit_id=10,
        ),
        Parameter(
            id=18,
            name="SAT-DELTA-4_temperature",
            unit_of_measurement="°C",
            parameter_type="thermal",
            unit_id=11,
        ),
        Parameter(
            id=19,
            name="SAT-DELTA-4_pressure",
            unit_of_measurement="bar",
            parameter_type="pressure",
            unit_id=11,
        ),
        Parameter(
            id=20,
            name="SAT-DELTA-4_signal_strength",
            unit_of_measurement="dBm",
            parameter_type="signal",
            unit_id=12,
        ),
        # SAT-EPSILON-5 parameters
        Parameter(
            id=21,
            name="SAT-EPSILON-5_voltage",
            unit_of_measurement="V",
            parameter_type="electrical",
            unit_id=13,
        ),
        Parameter(
            id=22,
            name="SAT-EPSILON-5_battery_level",
            unit_of_measurement="%",
            parameter_type="power",
            unit_id=13,
        ),
        Parameter(
            id=23,
            name="SAT-EPSILON-5_temperature",
            unit_of_measurement="°C",
            parameter_type="thermal",
            unit_id=14,
        ),
        Parameter(
            id=24,
            name="SAT-EPSILON-5_pressure",
            unit_of_measurement="bar",
            parameter_type="pressure",
            unit_id=15,
        ),
        Parameter(
            id=25,
            name="SAT-EPSILON-5_signal_strength",
            unit_of_measurement="dBm",
            parameter_type="signal",
            unit_id=15,
        ),
        # SAT-ZETA-6 units
        Parameter(
            id=26,
            name="SAT-ZETA-6_voltage",
            unit_of_measurement="V",
            parameter_type="electrical",
            unit_id=16,
        ),
        Parameter(
            id=27,
            name="SAT-ZETA-6_battery_level",
            unit_of_measurement="%",
            parameter_type="power",
            unit_id=16,
        ),
        Parameter(
            id=28,
            name="SAT-ZETA-6_temperature",
            unit_of_measurement="°C",
            parameter_type="thermal",
            unit_id=17,
        ),
        Parameter(
            id=29,
            name="SAT-ZETA-6_pressure",
            unit_of_measurement="bar",
            parameter_type="pressure",
            unit_id=17,
        ),
        Parameter(
            id=30,
            name="SAT-ZETA-6_signal_strength",
            unit_of_measurement="dBm",
            parameter_type="signal",
            unit_id=18,
        ),
    ]
    session.add_all(parameters)
    session.commit()


def seed_telemetrydata(hours=24, interval_seconds=10):
    start_time = datetime.now() - timedelta(hours=hours)
    total_points = int((hours * 3600) / interval_seconds)

    parameters = session.query(Parameter).all()

    logging.info(f"Generating {total_points} data points per parameter...")

    all_data = []

    for parameter in parameters:
        for i in range(total_points):
            timestamp = start_time + timedelta(seconds=i * interval_seconds)
            value = 0
            if parameter.parameter_type == "electrical":
                value = round(random.uniform(11.5, 13.0), 2)
            elif parameter.parameter_type == "thermal":
                value = round(random.uniform(-20, 50), 2)
            elif parameter.parameter_type == "pressure":
                value = round(random.uniform(0.8, 1.2), 2)
            elif parameter.parameter_type == "battery_level":
                value = round(random.uniform(0, 100), 2)
            elif parameter.parameter_type == "signal":
                value = round(random.uniform(-90, -40), 2)
            data_record = {
                "parameter_id": parameter.id,
                "value": value,
                "timestamp": timestamp.strftime("%Y-%m-%d %H:%M:%S"),
            }
            all_data.append(data_record)

    session.bulk_insert_mappings(TelemetryData, all_data)
    session.commit()


def clear_all():
    logging.info("Clearing all tables...")

    session.query(TelemetryData).delete()
    session.query(Parameter).delete()
    session.query(Unit).delete()
    session.query(Satellite).delete()
    session.query(Status).delete()

    session.commit()
    logging.info("All tables cleared.")


def main():

    clear_all()

    logging.info("Seeding Status...")
    seed_status()
    logging.info("Seeding Satellites...")
    seed_satellites()
    logging.info("Seeding Units...")
    seed_units()
    logging.info("Seeding Parameters...")
    seed_parameters()
    seed_telemetrydata(hours=24, interval_seconds=10)


if __name__ == "__main__":
    main()
