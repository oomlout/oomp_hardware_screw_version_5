@echo off
setlocal
pushd "%~dp0"
if errorlevel 1 exit /b 1
echo Building the seven Confirmat sizes. Pass --geometry-only to skip Blender.
python "%~dp0action_make_all.py" --filter "hardware_screw_wood_mdf_confirmat_*" %*
set "model_exit=%errorlevel%"
popd
exit /b %model_exit%
