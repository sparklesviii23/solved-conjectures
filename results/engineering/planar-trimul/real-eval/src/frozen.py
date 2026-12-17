"""© 2026 Vlad-Andrei Pomirleanu."""
import sys, json, time, random
from pathlib import Path
import numpy as np
import torch

panel=json.load(open('panel.json'))
spec=json.load(open('spec.json'))
started=time.monotonic()


def save(name, value):
    path=Path('out',name+'.json')
    tmp=path.with_suffix('.tmp')
    tmp.write_text(json.dumps(value,allow_nan=False))
    tmp.replace(path)


def seed():
    torch.manual_seed(101)
    random.seed(101)
    np.random.seed(101)


def run(names, callback, samples):
    from runner import predict_rna as runner
    names=spec.get('targets') or names
    entries=[dict(name=k,sequences=[dict(rnaSequence=dict(sequence=panel[k]['sequence'],count=1))]) for k in names]
    Path('inputs.json').write_text(json.dumps(entries))
    @torch.no_grad()
    def process(self,configs):
        loader=runner.get_rna_inference_dataloader(configs=configs)
        default=configs.infer_setting.sample_diffusion_chunk_size
        assert not self.model.training
        for batch in runner.reseeded_batches(loader,101,configs.deterministic):
            data,atoms,err=batch[0]
            assert not err,err
            tag=data['sample_name']
            n=int(data['N_token'].item())
            assert n==len(panel[tag]['sequence'])
            self.update_model_configs(runner.update_inference_configs(configs,n,int(data['N_atom'].item()),default))
            seed()
            print('STUDY start',tag,n,time.monotonic()-started,flush=True)
            callback(self,data,atoms,tag,panel[tag])
            torch.cuda.empty_cache()
            print('STUDY complete',tag,time.monotonic()-started,flush=True)
    runner.infer_predict=process
    sys.argv[1:]=('--use_wandb False --input_json_path inputs.json --dump_dir scratch '
        '--load_checkpoint_dir release_data/checkpoints --model_name nucleo_post_casp '
        f'--seeds 101 --sample_diffusion.N_sample {samples} --ranking.top_n {samples} --ranking.rank_by plddt '
        '--triangle_multiplicative torch --triangle_attention torch --dtype fp32 --enable_tf32 False').split()
    runner.run()
