To postprocess RBO run the following Python script with arguments:

python3 post_rbo_sphere_timeseries.py \
  --cvg lvi_3d_Shivakumar1983_1-rbody.sld.cvg \
  --out indenter \
  --steps 1  \
  --center 0.0 0.0 22.21 \
  --radius 19.0 \
  --ntheta 64 \
  --nphi 32 \
  --case lvi_3d_Shivakumar1983_1.ensi.case

python3 post_rbo_circle_timeseries.py \
  --cvg ./lvi_2d_rbody_analy_expl-rbody.sld.cvg \
  --out ./indenter \
  --steps 1  \
  --center 4.0 9.01 0.0 \
  --radius 8.0 \
  --npts 180 \
  --prefix circle \
  --initial-state 0 0 0 0 -3162.247 0 0 -9810 0 \
  --case lvi_2d_rbody_analy_expl.ensi.case

python3 post_rbo_window_timeseries_v1.py \
  --cvg ./lvi-SON_L2_05J-rbody.sld.cvg \
  --out ./support_fixture_base \
  --center 0.0 0.0 0.0 \
  --window-size 125.0 75.0 \
  --plane-size 300.0 300.0

