import time
import json

Refer_Judge_ROOT = '.../Refer_Judge'   # Change this
API_KEY = 'sk-xxxxxxxxxxxxxxxxxxxxxxxxxxx' # Change this
ScanNet_ROOT = '../data/ScanNet/scans'
ScanNet_Frame_ROOT = '../data/ScanNet/frames/scannet_frames_25k'
process_json_path = '../ScanRefer_Justice/ScanRefer_justice.json'  # Change this
ScanRefer_filtered_path = Refer_Judge_ROOT + '../data/ScanRefer/ScanRefer_filtered.json'  # Change this

record_token_mark = True      # record the token cost or not
batch_size = 32  # Number of processes
JOB_MARK_List = [4, 5, 6, 7, 8]   # Thoughts in Refer-Judge
timestamp = time.strftime("%m%d_%H_%M")
model_name = 'gpt-4o'   # choose your model
exp_name = timestamp

file_name = '_'.join([exp_name, model_name])
dirt_name = Refer_Judge_ROOT + f"/outputs/{file_name}"
log_file = Refer_Judge_ROOT + f"/outputs/{file_name}/token_usage_log.txt"
save_name = Refer_Judge_ROOT + f'/outputs/{file_name}/' + '{}_{}.json'

org_data = json.load(open(process_json_path))