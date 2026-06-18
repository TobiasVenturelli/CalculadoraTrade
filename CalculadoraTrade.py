import sys
try:
    from rich.console import Console
    from rich.panel import Panel
    from rich.table import Table
    from rich.prompt import Prompt, FloatPrompt
except ImportError:
    print("La librería 'rich' no está instalada.")
    print("Por favor instala ejecutando: pip install -r requirements.txt")
    sys.exit(1)

console = Console()

def main():
    while True:
        console.print("\n")
        console.print(Panel.fit("[bold blue]CalculadoraTrade (Futuros Perpetuos)[/bold blue]", subtitle="By Antigravity"))
        
        riesgo = FloatPrompt.ask("[yellow]¿Cuánto estás dispuesto a perder como máximo si toca el Stop Loss? (USDT)[/yellow]")
        precio_entrada = FloatPrompt.ask("[yellow]Ingresa tu Precio de Entrada exacto[/yellow]")
        precio_sl = FloatPrompt.ask("[yellow]Ingresa tu Precio de Stop Loss exacto[/yellow]")
        
        if precio_entrada <= 0 or precio_sl <= 0:
            console.print("[red]Los precios deben ser mayores a 0[/red]")
            continue
            
        if precio_entrada == precio_sl:
            console.print("[red]El precio de entrada no puede ser igual al de Stop Loss[/red]")
            continue
            
        sl_pct = abs(precio_entrada - precio_sl) / precio_entrada * 100
        
        # Tamaño de posicion = Riesgo / (Stop loss % / 100)
        pos_size = riesgo / (sl_pct / 100)
        
        console.print("\n")
        precio_sl_fmt = f"{precio_sl:.10f}".rstrip('0').rstrip('.')
        console.print(Panel(f"[bold green]Para arriesgar exactamente ${riesgo:.2f} con un SL en {precio_sl_fmt} (Distancia de {sl_pct:.2f}%), \ntu TAMAÑO DE POSICIÓN debe ser de: ${pos_size:.2f} USDT[/bold green]", expand=False))
        
        table = Table(title=f"Opciones (Para Posición de ${pos_size:.2f})")
        table.add_column("Apalancamiento", justify="right", style="cyan", no_wrap=True)
        table.add_column("Margen a poner (USDT)", justify="right", style="green")
        
        apalancamientos = [1, 2, 5, 10, 20, 50, 100, 125, 150]
        
        for ap in apalancamientos:
            margen_necesario = pos_size / ap
            riesgo_liquidacion = ap * sl_pct
            
            if riesgo_liquidacion >= 100:
                riesgo_txt = "[red](¡LIQUIDA ANTES DEL SL!)[/red]"
            elif riesgo_liquidacion >= 85:
                riesgo_txt = "[yellow](Riesgo de liquidación por spread)[/yellow]"
            else:
                riesgo_txt = ""
                
            table.add_row(f"{ap}x", f"${margen_necesario:.2f} {riesgo_txt}")
            
        console.print(table)
        console.print("[dim italic]Nota: Las comisiones (Taker/Maker) se calculan sobre el TAMAÑO DE POSICIÓN, no sobre tu margen. Elige un apalancamiento que no diga 'Riesgo de liquidación'.[/dim italic]")
        
        continuar = Prompt.ask("\n¿Deseas calcular otro trade?", choices=["s", "n"], default="s")
        if continuar.lower() == "n":
            console.print("[bold yellow]¡Buenas operaciones![/bold yellow]")
            sys.exit(0)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        console.print("\n[bold yellow]Saliendo de la calculadora...[/bold yellow]")
        sys.exit(0)
