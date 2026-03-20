from ftplib import print_line

from transmitter_antenna_nuevo import TransmitterAntenna
from rx_device_nuevo import RxDevice
import metrics as me
import math_utils as mu



if __name__ == '__main__':

    # Scenario initial configuration
    p_noise = mu.dbm_to_lineal_units(-70) # mW

    # Object instance
    tx_1 = TransmitterAntenna("TX_1", (30, 80), 7, 10, 2.4, 17, 4)
    tx_2 = TransmitterAntenna("TX_2", (20, 30), 7, 7, 6, 19, 9)
    tx_3 = TransmitterAntenna("TX_3", (50, 90), 7, 20, 6, 20, 5)
    tx_4 = TransmitterAntenna("TX_4", (65, 70), 7, 10, 2.4, 17, 2)
    tx_5 = TransmitterAntenna("TX_5", (60, 40), 7, 12, 2.4, 21, 8)
    tx_6 = TransmitterAntenna("TX_6", (40, 65), 7, 20, 6, 18, 9)
    vector_transmisores = [tx_1, tx_2, tx_3, tx_4, tx_5, tx_6]

    vector_posiciones = [(80,80), (30,20), (80,20), (80,30)]
    rx_1 = RxDevice("RX_1", (35,80), 1.5, 2, 0, vector_posiciones)

    print("Devices initialized")
    print("")

    for i in range(0, len(rx_1.RX_steps)):

        rx_1.RX_position = rx_1.RX_steps[i]
        print("Position: " + str(rx_1.RX_position))

        # ! Calculate link budgets
        dist = []
        losses = []
        received_power_mw = []

        for tx in vector_transmisores:
            d = mu.calculate_distance(tx.TX_position, rx_1.RX_position)
            loss = me.free_space_path_losses(d, tx.TX_frequency)
            power_mw = mu.dbm_to_lineal_units(me.received_power(tx.TX_gain, rx_1.RX_gain, tx.TX_power, loss))

            dist.append(d)
            losses.append(loss)
            received_power_mw.append(power_mw)

        # Print all received powers
        print("Potencia recibida en el receptor por cada transmisor:")
        for j, tx in enumerate(vector_transmisores):
            print(f"{tx.TX_id}: {mu.lineal_units_to_dbm(received_power_mw[j])} dBm")

        # ! Connect
        pos_vector_connectado = received_power_mw.index(max(received_power_mw))
        transmisor_conectado = vector_transmisores[pos_vector_connectado]
        print(f"Selected TX: {transmisor_conectado.TX_id} with power {mu.lineal_units_to_dbm(received_power_mw[pos_vector_connectado])} dBm")

        if transmisor_conectado.TX_id != rx_1.connected_TX:
            rx_1.connected_TX = transmisor_conectado

        rx_1.RX_power = mu.lineal_units_to_dbm(received_power_mw[pos_vector_connectado])
        rx_1.RX_bandwidth = vector_transmisores[pos_vector_connectado].TX_bandwidth

        if len(vector_transmisores[pos_vector_connectado].connected_devices) == 0:
            vector_transmisores[pos_vector_connectado].connected_devices.append(rx_1.RX_id)

        # * Calculate interference
        p_interf = 0
        for j, tx in enumerate(vector_transmisores):
            if pos_vector_connectado == j:
                p_signal = received_power_mw[j]
            elif tx.TX_frequency == transmisor_conectado.TX_frequency:
                p_interf += received_power_mw[j]

        # ! Calculate capacity
        sinr = me.calculate_sinr(mu.lineal_units_to_dbm(p_signal), (p_noise), p_interf)
        c = me.capacity(rx_1.RX_bandwidth, mu.lineal_units_to_dbm(sinr))
        print("Capacity: " + str(c) + " Mbps")

        print("==================================")

