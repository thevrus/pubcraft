# Why we moved off Kubernetes

In today's fast-moving infrastructure world, many teams are asking whether Kubernetes is right for them. We asked that question too. It took us a while to answer it, and the answer turned out to be no, which is the subject of this post, and I'll get to the details shortly, but first some background on who we are and what we run.

We are six engineers. We run a scheduling product for dental clinics. At peak, which is Monday at 8:05 a.m. Eastern when every receptionist in the country opens the calendar at once, we serve about 400 requests per second. That is not a typo and it is not a big number.

For three years we ran that on a 14-node Kubernetes cluster. Fourteen nodes, for 400 requests per second. I have seen home labs with better ratios.

The cluster cost us $11,200 a month in March 2025. Of that, we measured $3,900 as actual workload. The rest was the control plane, three "system" node pools nobody remembered creating, a service mesh we adopted in 2022 because a conference talk was persuasive, and a logging pipeline that mostly logged the service mesh.

The money was not the worst part. The worst part was Tuesdays. We upgraded on Tuesdays, and in 2024 we spent 31 Tuesdays on cluster upgrades, certificate rotations, or cleaning up after one of those. Dana, who joined to build the patient-reminder feature, shipped her first reminder in month five. She spent months one through four learning why a pod was Pending.

In April 2025 we moved everything to four plain VMs behind a load balancer, deployed with a 60-line shell script and systemd. The migration took nine working days. The bill for May was $2,870.

I'm not saying Kubernetes is bad. I'm saying we were a six-person company cosplaying as a platform team, and nobody had the heart to tell us.

What we lost: autoscaling we never triggered, rolling deploys (the script does them, less elegantly), and the ability to say "our cluster" in meetings.

What we got back: Tuesdays.
