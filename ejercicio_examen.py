from transmitter_antenna_nuevo import TransmitterAntenna
from rx_device import RxDevice
import metrics as me
import math_utils as mu

if __name__ == '__main__':

    # Scenario initial configuration
    p_noise = mu.dbm_to_lineal_units(-60) # mW

    # Object instance
    tx_1 = TransmitterAntenna("TX_1", (30,80), 7, 10, 2.3, 17, 4)
    tx_2 = TransmitterAntenna("TX_2", (20,30), 7, 7,6, 19, 9)
    tx_3 = TransmitterAntenna("TX_3", (50,90), 7, 20, 6, 20, 5)
    tx_4 = TransmitterAntenna("TX_4", (65,70), 7, 10, 2.4, 17, 2)
    tx_5 = TransmitterAntenna("TX_5", (60,40), 7, 12, 2.4, 21, 8)
    tx_6 = TransmitterAntenna("TX_6", (40,65), 7, 20, 6, 18, 9)
    vector_transmisores = [tx_1, tx_2, tx_3, tx_4, tx_5, tx_6]

    rx_1 = RxDevice("RX_1", (30,80), 1.5, 5, 0)
    rx_2 = RxDevice("RX_2", (55, 80), 1.5, 5, 0)
    rx_3 = RxDevice("RX_3", (45, 45), 1.5, 5, 0)


    # ! Connect all receivers to TX_6
    vector_transmisores[5].connected_devices.append(rx_1.RX_id) # Conectamos RX_1 a TX_6
    rx_1.RX_bandwidth = tx_6.TX_bandwidth / len(vector_transmisores[5].connected_devices)  # Repartimos el ancho de banda a RX_1

    vector_transmisores[5].connected_devices.append(rx_2.RX_id) # Conectamos RX_2 a TX_6
    rx_2.RX_bandwidth = tx_6.TX_bandwidth / len(vector_transmisores[5].connected_devices)  # Repartimos el ancho de banda a RX_2

    vector_transmisores[5].connected_devices.append(rx_3.RX_id) # Conectamos RX_3 a TX_6
    rx_3.RX_bandwidth = vector_transmisores[5].TX_bandwidth / len(vector_transmisores[5].connected_devices)  # Repartimos el ancho de banda a RX_3

    # ! Calculate link budgets (RX_1)
    d_e1 = mu.calculate_distance(vector_transmisores[5].TX_position, rx_1.RX_position)
    losses_e1 = me.free_space_path_losses(d_e1, vector_transmisores[5].TX_frequency)
    p_signal_e1_dbm = me.received_power(vector_transmisores[5].TX_gain, rx_1.RX_gain, vector_transmisores[5].TX_power, losses_e1)

    # * Calculate interference
    p_interf_e1 = 0
    for i in range(0, len(vector_transmisores)-1):
        if vector_transmisores[i].TX_frequency == vector_transmisores[5].TX_frequency:
            d_aux = mu.calculate_distance(vector_transmisores[i].TX_position, rx_1.RX_position)
            losses_aux = me.free_space_path_losses(d_aux, vector_transmisores[i].TX_frequency)
            p_signal_aux_dbm = me.received_power(vector_transmisores[i].TX_gain, rx_1.RX_gain, vector_transmisores[i].TX_power, losses_aux)
            p_interf_e1 += mu.dbm_to_lineal_units(p_signal_aux_dbm)

    # ! Calculate capacity
    sinr_e1 = me.calculate_sinr(p_signal_e1_dbm, mu.dbm_to_lineal_units(p_noise), p_interf_e1)
    c_e1 = me.capacity(rx_1.RX_bandwidth, mu.lineal_units_to_dbm(sinr_e1))

    # ! Calculate link budgets (RX_2)
    d_e2 = mu.calculate_distance(vector_transmisores[5].TX_position, rx_2.RX_position)
    losses_e2 = me.free_space_path_losses(d_e2, vector_transmisores[5].TX_frequency)
    p_signal_e2_dbm = me.received_power(vector_transmisores[5].TX_gain, rx_2.RX_gain, vector_transmisores[5].TX_power, losses_e2)

    # * Calculate interference
    p_interf_e2 = 0
    for i in range(0, len(vector_transmisores) -1):
        if vector_transmisores[i].TX_frequency == vector_transmisores[5].TX_frequency:
            d_aux = mu.calculate_distance(vector_transmisores[i].TX_position, rx_2.RX_position)
            losses_aux = me.free_space_path_losses(d_aux, vector_transmisores[i].TX_frequency)
            p_signal_aux_dbm = me.received_power(vector_transmisores[i].TX_gain, rx_2.RX_gain, vector_transmisores[i].TX_power, losses_aux)
            p_interf_e2 += mu.dbm_to_lineal_units(p_signal_aux_dbm)

    # ! Calculate capacity
    sinr_e2 = me.calculate_sinr(p_signal_e2_dbm, mu.dbm_to_lineal_units(p_noise), p_interf_e2)
    c_e2 = me.capacity(rx_2.RX_bandwidth, mu.lineal_units_to_dbm(sinr_e2))


    # ? Calcular la capacidad del transmisor 3 pero el cálculo de la SINR tiene que ser obligatoriamente calculado de otra manera


    # ! Calculate link budgets (RX_3)
    d_e3 = mu.calculate_distance(vector_transmisores[5].TX_position, rx_3.RX_position)
    losses_e3 = me.free_space_path_losses(d_e3, vector_transmisores[5].TX_frequency)
    p_signal_e3_dbm = me.received_power(vector_transmisores[5].TX_gain, rx_3.RX_gain, vector_transmisores[5].TX_power, losses_e3)

    # * Calculate interference
    p_interf_e3 = 0
    for i in range(len(vector_transmisores)):  # Recorremos todos los transmisores
        if i != 5 and vector_transmisores[i].TX_frequency == vector_transmisores[5].TX_frequency:  # Excluir TX_6
            d_aux = mu.calculate_distance(vector_transmisores[i].TX_position, rx_3.RX_position)
            losses_aux = me.free_space_path_losses(d_aux, vector_transmisores[i].TX_frequency)
            p_signal_aux_dbm = me.received_power(vector_transmisores[i].TX_gain, rx_3.RX_gain, vector_transmisores[i].TX_power, losses_aux)
            p_interf_e3 +=p_signal_aux_dbm  # Convertir a lineal y sumar

    sinr_e3 = me.calculate_sinr(p_signal_e3_dbm, mu.dbm_to_lineal_units(p_noise), mu.dbm_to_lineal_units(p_interf_e3))
    c_e3 = me.capacity(rx_3.RX_bandwidth, mu.lineal_units_to_dbm(sinr_e3))
    print("=============================")
    print("SINR E1: " + str(mu.lineal_units_to_dbm(sinr_e1)) + " dB")
    print("Capacity E1: " + str(c_e1) + " Mbs")
    print("Potencia de interferencia: " + str(p_interf_e1) + " mW // " + str(mu.lineal_units_to_dbm(p_interf_e1)) + " dB")
    print("=============================")
    print("SINR E2: " + str(mu.lineal_units_to_dbm(sinr_e2)) + " dB")
    print("Capacity E2: " + str(c_e2) + " Mbs")
    print("Potencia de interferencia: " + str(p_interf_e2) + " mW // " + str(mu.lineal_units_to_dbm(p_interf_e2)) + " dB")
    print("=============================")
    print("SINR E3: " + str(mu.lineal_units_to_dbm(sinr_e3)) + " dB")
    print("Capacity E3: " + str(c_e3) + " Mbs")
    print("Potencia de interferencia: " + str(mu.dbm_to_lineal_units(p_interf_e3)) + " mW //" + str(p_interf_e3) + " dB" )
    print("=============================")


