# Vivado Synthesis & Simulation Automation Script
create_project -force coac_vivado_proj ./vivado_proj -part xc7a35tcpg236-1
add_files -norecurse {../verilog/pe_array.v}
add_files -fileset sim_1 -norecurse {../verilog/tb_pe_array.v}
update_compile_order -fileset sources_1
set_property top tb_pe_array [get_filesets sim_1]
# Run behavioral simulation
launch_simulation
# Run synthesis
synth_design -top pe_array -part xc7a35tcpg236-1
report_utilization -file utilization_report.txt
