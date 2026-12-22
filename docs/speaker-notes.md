# Five-minute presentation guide

## 1 · The scheduling decision (0:00–0:20)

When a deep learning job arrives and the GPUs are busy, should the operating system let it share a GPU or make it wait? We reproduced a scheduler called Castor and tested three changes to see when sharing actually helps.

## 2 · Two jobs, one GPU (0:20–0:55)

Look at the top row. Job A needs another 60 seconds. If B waits and then runs for 20 seconds, they finish at 60 and 80 seconds. The average is 70. In the lower row, both run more slowly while sharing. B still finishes at 30 seconds, and A finishes at 70. Their average drops to 50 seconds. But A now blocks a third job for ten extra seconds. Castor has to weigh those costs.

## 3 · The experiment (0:55–1:30)

We measured 14 training models on Tesla T4 GPUs and used two real job traces, Philly and Venus. The clusters of 32 and 128 GPUs were simulated. Each policy saw the same jobs for each seed. One event loop releases completed jobs before scheduling arrivals. Jobs receive their whole GPU allocation together, so two jobs cannot each hold half the devices while waiting for the other half.

## 4 · The original result and our replay (1:30–2:15)

The paper reported 26 to 52 percent lower average completion time against several schedulers. We reproduced only part of that benefit. At 32 GPUs, Castor beat shortest job first by about a quarter on both traces. Now look at Philly in the 128-GPU chart. Sharing saved about half an hour in the queue but added over an hour of execution. Against Lucid on Venus, the paper reported a 13.7 percent reduction. We observed a 35.5 percent increase. Hardware, workload and simulation assumptions differed, so GPU count alone cannot explain the reversal.

## 5 · Prediction error (2:15–2:45)

First, we changed what the scheduler believed while holding actual simulated speeds fixed. On 128-GPU Philly, consistently underestimating the slowdown by 40 percent raised completion time by a third compared with perfect estimates. Random errors of the same maximum size had a smaller average effect and wider uncertainty. A consistently optimistic scheduler keeps accepting costly pairs.

## 6 · Aging (2:45–3:20)

Next, we gave long-waiting jobs priority and reserved a future slot. Smaller jobs could still run if they finished before that slot. We used the 90th percentile of the original waiting times as the threshold. On Philly, the longest wait fell by about 35 percent, but the average job took 15 percent longer. On Venus, even the longest wait increased. A reservation can move the delay to another job.

## 7 · Our sharing rule (3:20–3:55)

Finally, we charged sharing for delaying the queue and required a safety margin. In this example, sharing costs 100 seconds against 140 for waiting. Eight queued jobs, ten seconds of delay and a quarter of the GPUs give a 20-second penalty. Adding a 25 percent margin to 120 gives 150. Now waiting wins. These are illustrative values, and we tuned the parameters separately for each workload.

## 8 · The result (3:55–4:35)

The graph compares against exclusive shortest job first. The numbers on the right compare against Castor. Our rule reduced mean completion time by 9.8 percent on Philly and 25.3 percent on Venus relative to Castor. Look at what changed on Venus. Originally, nearly 72 percent of jobs started by sharing. The tuned rule brought that to zero. It matched exclusive scheduling because it chose to do exactly the same thing.

## 9 · Conclusion (4:35–5:00)

Sharing helps when the queue time saved outweighs the slowdown it causes. Prediction errors, long waits and the cost to other jobs all affect that balance. Our strongest improvement came from learning when to decline sharing. Next, we would hold the workload fixed and vary only the number of GPUs.
