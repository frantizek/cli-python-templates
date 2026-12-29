"""Una opción con guion se convierte en un argumento con guion bajo."""

import argparse
import unittest

import click
from click.testing import CliRunner


@click.command()
@click.option("--output-file", required=True)
def incorrecto(outputfile):
    click.echo(outputfile)


@click.command()
@click.option("--output-file", required=True)
def corregido(output_file):
    click.echo(output_file)


class TestMigracionClick(unittest.TestCase):
    def test_nombre_incorrecto(self):
        resultado = CliRunner().invoke(incorrecto, ["--output-file", "salida.txt"])
        self.assertNotEqual(resultado.exit_code, 0)
        self.assertIsInstance(resultado.exception, TypeError)
        self.assertIn("output_file", str(resultado.exception))

    def test_mismo_nombre_que_en_argparse(self):
        argumentos = ["--output-file", "mis datos.csv"]
        parser = argparse.ArgumentParser()
        parser.add_argument("--output-file", required=True)
        opciones = parser.parse_args(argumentos)

        resultado = CliRunner().invoke(corregido, argumentos)
        self.assertEqual(resultado.exit_code, 0, resultado.exception)
        self.assertEqual(resultado.output, f"{opciones.output_file}\n")
