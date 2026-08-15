


#
#   本函数是将recorder.txt的内容，按格式输出到excel表格中


import openpyxl
import time
import os

import pandas as pd
import numpy as np

def TimestampCarla(inputFileContent, outputFile, column0):

    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'TimestampCarla' in line]

    ls = []
    for i in range(0,len(vel_line)):
        # 从行中提取VehicleVel的值
        vel_temp = vel_line[i].split(':')[1]  # 先提取   例，vel_temp为字符串“666201,”
        vel_value = vel_temp.split(',')[0]     # 再split一下即可
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active

    # Write the inputFileContent to the worksheet
    start_row = 2  # Starting row of the inputFileContent in the worksheet
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    # Save the workbook to a specified location
    wb.save(outputFile)
    print(column0)


def TimestampDevice(inputFileContent, outputFile, column0):

    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'TimestampDevice' in line]

    ls = []
    for i in range(0,len(vel_line)):
        # 从行中提取VehicleVel的值
        vel_temp = vel_line[i].split(':')[2]  # 先提取   例，vel_temp为字符串“2783191,FrameSequence”
        vel_value = vel_temp.split(',')[0]     # 再split一下即可
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)

    print(column0)

def FrameSequence(inputFileContent, outputFile, column0):

    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'TimestampDevice' in line]

    ls = []
    for i in range(0,len(vel_line)):
        # 从行中提取VehicleVel的值
        vel_temp = vel_line[i].split(':')[3]  # 先提取   例，vel_temp为字符串“149457,COMBINED”
        vel_value = vel_temp.split(',')[0]     # 再split一下即可
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active

    # Write the inputFileContent to the worksheet
    start_row = 2  # Starting row of the inputFileContent in the worksheet
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    # Save the workbook to a specified location
    wb.save(outputFile)
    print(column0)

def GazeDirXCOMBINED(inputFileContent, outputFile, column0):

    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'COMBINED:{GazeDir' in line]

    ls = []
    for i in range(0,len(vel_line)):
        # 从行中提取VehicleVel的值
        vel_temp1 = vel_line[i].split(':')[5]  # 先提取   例，vel_temp为字符串“X=1.000 Y=0.000 Z=0.000,GazeOrigin”
        vel_temp2 = vel_temp1.split(' ')[0]     #   "X=1.000"
        vel_value = vel_temp2.split('=')[1] 
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据

    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active

    # Write the inputFileContent to the worksheet
    start_row = 2  # Starting row of the inputFileContent in the worksheet
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    # Save the workbook to a specified location
    wb.save(outputFile)
    print(column0)

def GazeDirYCOMBINED(inputFileContent, outputFile, column0):
    

    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'COMBINED:{GazeDir' in line]

    ls = []
    for i in range(0,len(vel_line)):
        # 从行中提取VehicleVel的值
        vel_temp1 = vel_line[i].split(':')[5]  # 先提取   例，vel_temp为字符串“X=1.000 Y=0.000 Z=0.000,GazeOrigin”
        vel_temp2 = vel_temp1.split(' ')[1]     #   "Y=0.000"
        vel_value = vel_temp2.split('=')[1] 
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active

    # Write the inputFileContent to the worksheet
    start_row = 2  # Starting row of the inputFileContent in the worksheet
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    # S6ave the workbook to a specified location
    wb.save(outputFile)
    print(column0)

def GazeDirZCOMBINED(inputFileContent, outputFile, column0):

    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'COMBINED:{GazeDir' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[5]  # 先提取   例，vel_temp为字符串“X=1.000 Y=0.000 Z=0.000,GazeOrigin”
        vel_temp2 = vel_temp1.split(' ')[2]     #   "Z=0.000,GazeOrigin"
        vel_temp3 = vel_temp2.split(',')[0]    #   "Z=0.000,GazeOrigin"   
        vel_value = vel_temp3.split('=')[1]     #   "Z=0.000"
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active

    # Write the inputFileContent to the worksheet
    start_row = 2  # Starting row of the inputFileContent in the worksheet
    for i in range(len(ls)):
        #print(ls[i])
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    # Save the workbook to a specified location
    wb.save(outputFile)
    print(column0)

def GazeOriginXCOMBINED(inputFileContent, outputFile, column0):

    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'COMBINED:{GazeDir' in line]

    ls = []
    for i in range(0,len(vel_line)):
        # 从行中提取VehicleVel的值
        vel_temp1 = vel_line[i].split(':')[6]  # 先提取   例，vel_temp为字符串“X=0.000 Y=0.000 Z=0.000,GazeValid”
        vel_temp2 = vel_temp1.split(' ')[0]     #   "X=0.000"
        vel_value = vel_temp2.split('=')[1]     
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


def GazeOriginYCOMBINED(inputFileContent, outputFile, column0):

    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'COMBINED:{GazeDir' in line]

    ls = []
    for i in range(0,len(vel_line)):
        # 从行中提取VehicleVel的值
        vel_temp1 = vel_line[i].split(':')[6]  # 先提取   例，vel_temp为字符串“X=0.000 Y=0.000 Z=0.000,GazeValid”
        vel_temp2 = vel_temp1.split(' ')[1]     #   "Y=0.000"
        vel_value = vel_temp2.split('=')[1]     
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)

def GazeOriginZCOMBINED(inputFileContent, outputFile, column0):

    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'COMBINED:{GazeDir' in line]

    ls = []
    for i in range(0,len(vel_line)):
        # 从行中提取VehicleVel的值
        vel_temp1 = vel_line[i].split(':')[6]  # 先提取   例，vel_temp为字符串“X=0.000 Y=0.000 Z=0.000,GazeValid”
        vel_temp2 = vel_temp1.split(' ')[2]     #   "Z=0.000,GazeValid"
        vel_temp3 = vel_temp2.split(',')[0]    #   "Z=0.000,GazeValid"       
        vel_value = vel_temp3.split('=')[1]     #   "Z=0.000"
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)

def GazeValidCOMBINED(inputFileContent, outputFile, column0):

   # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'COMBINED:{GazeDir' in line]

    ls = []
    for i in range(0,len(vel_line)):
        # 从行中提取VehicleVel的值
        vel_temp1 = vel_line[i].split(':')[7]  # 先提取   例，vel_temp为字符串“0,GazeVergence”
        vel_value = vel_temp1.split(',')[0]     
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


def GazeVergenceCOMBINED(inputFileContent, outputFile, column0):

   # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'COMBINED:{GazeDir' in line]

    ls = []
    for i in range(0,len(vel_line)):
        # 从行中提取VehicleVel的值
        vel_temp1 = vel_line[i].split(':')[8]  # 先提取   例，vel_temp为字符串“0.0000,},LEFT”
        vel_value = vel_temp1.split(',')[0]     
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


def GazeDirXLEFT(inputFileContent, outputFile, column0):

    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'COMBINED:{GazeDir' in line]

    ls = []
    for i in range(0,len(vel_line)):
        # 从行中提取VehicleVel的值
        vel_temp1 = vel_line[i].split(':')[10]  # 先提取   例，vel_temp为字符串“X=1.000 Y=0.000 Z=0.000,GazeOrigin”
        vel_temp2 = vel_temp1.split(' ')[0]     #   "X=1.000"      
        vel_value = vel_temp2.split('=')[1] 
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


def GazeDirYLEFT(inputFileContent, outputFile, column0):

    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'COMBINED:{GazeDir' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[10]  # 先提取   例，vel_temp为字符串“X=1.000 Y=0.000 Z=0.000,GazeOrigin”
        vel_temp2 = vel_temp1.split(' ')[1]     #   "Y=0.000"          
        vel_value = vel_temp2.split('=')[1] 
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


def GazeDirZLEFT(inputFileContent, outputFile, column0):

    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'COMBINED:{GazeDir' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[10]  # 先提取   例，vel_temp为字符串“X=1.000 Y=0.000 Z=0.000,GazeOrigin”
        vel_temp2 = vel_temp1.split(' ')[2]     #   "Z=0.000,GazeOrigin"
        vel_temp3 = vel_temp2.split(',')[0]    #   "Z=0.000,GazeOrigin"    
        vel_value = vel_temp3.split('=')[1]     #   "Z=0.000"
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


def GazeOriginXLEFT(inputFileContent, outputFile, column0):

    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'COMBINED:{GazeDir' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[11]  # 先提取   例，vel_temp为字符串“X=0.000 Y=0.000 Z=0.000,GazeValid”
        vel_temp2 = vel_temp1.split(' ')[0]     #   "X=0.000"
        vel_value = vel_temp2.split('=')[1]     
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据



    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


def GazeOriginYLEFT(inputFileContent, outputFile, column0):

    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'COMBINED:{GazeDir' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[11]  # 先提取   例，vel_temp为字符串“X=0.000 Y=0.000 Z=0.000,GazeValid”
        vel_temp2 = vel_temp1.split(' ')[1]     #   "Y=0.000"
        vel_value = vel_temp2.split('=')[1]     
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


def GazeOriginZLEFT(inputFileContent, outputFile, column0):

    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'COMBINED:{GazeDir' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[11]  # 先提取   例，vel_temp为字符串“X=0.000 Y=0.000 Z=0.000,GazeValid”
        vel_temp2 = vel_temp1.split(' ')[2]     #   "Z=0.000,GazeValid"
        vel_temp3 = vel_temp2.split(',')[0]    #   "Z=0.000,GazeValid"   
        vel_value = vel_temp3.split('=')[1]     #   "Z=0.000"
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


def GazeValidLEFT(inputFileContent, outputFile, column0):

    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'COMBINED:{GazeDir' in line]
    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[12]  # 先提取   例，vel_temp为字符串“0,EyeOpenness”
        vel_value = vel_temp1.split(',')[0]     
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


def EyeOpennessLEFT(inputFileContent, outputFile, column0):

   # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'COMBINED:{GazeDir' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[13]  # 先提取   例，vel_temp为字符串“0.0000,EyeOpennessValid”
        vel_value = vel_temp1.split(',')[0]     
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


def EyeOpennessValidLEFT(inputFileContent, outputFile, column0):

   # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'COMBINED:{GazeDir' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[14]  # 先提取   例，vel_temp为字符串“0,PupilDiameter”
        vel_value = vel_temp1.split(',')[0]     
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


def PupilDiameterLEFT(inputFileContent, outputFile, column0):

   # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'COMBINED:{GazeDir' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[15]  # 先提取   例，vel_temp为字符串“-1.0000,PupilPosition”
        vel_value = vel_temp1.split(',')[0]    
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


def PupilPositionXLEFT(inputFileContent, outputFile, column0):

    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'COMBINED:{GazeDir' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[16]  # 先提取   例，vel_temp为字符串“X=0.000 Y=0.000,PupilPositionValid”
        vel_temp2 = vel_temp1.split(' ')[0]     #   "X=0.000"
        vel_value = vel_temp2.split('=')[1]     
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


def PupilPositionYLEFT(inputFileContent, outputFile, column0):

    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'COMBINED:{GazeDir' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[16]  # 先提取   例，vel_temp为字符串“X=0.000 Y=0.000,PupilPositionValid”
        vel_temp2 = vel_temp1.split(' ')[1]     #   Y=0.000,PupilPositionValid
        vel_temp3 = vel_temp2.split(',')[0]     # "Y=0.000"
        vel_value = vel_temp3.split('=')[1]     
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


def PupilPositionValidLEFT(inputFileContent, outputFile, column0):
    
    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'COMBINED:{GazeDir' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[17]  # 先提取   例，vel_temp为字符串“0,},RIGHT”
        vel_value = vel_temp1.split(',')[0]     
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)    
    print(column0)




def GazeDirXRIGHT(inputFileContent, outputFile, column0):

    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'COMBINED:{GazeDir' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[19]  # 先提取   例，vel_temp为字符串“X=1.000 Y=0.000 Z=0.000,GazeOrigin”
        vel_temp2 = vel_temp1.split(' ')[0]     #   "X=1.000"
        vel_value = vel_temp2.split('=')[1] 
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


def GazeDirYRIGHT(inputFileContent, outputFile, column0):

    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'COMBINED:{GazeDir' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[19]  # 先提取   例，vel_temp为字符串“X=1.000 Y=0.000 Z=0.000,GazeOrigin”
        vel_temp2 = vel_temp1.split(' ')[1]     #   "Y=0.000"       
        vel_value = vel_temp2.split('=')[1] 
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


def GazeDirZRIGHT(inputFileContent, outputFile, column0):

    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'COMBINED:{GazeDir' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[19]  # 先提取   例，vel_temp为字符串“X=1.000 Y=0.000 Z=0.000,GazeOrigin”
        vel_temp2 = vel_temp1.split(' ')[2]     #   "Z=0.000,GazeOrigin"
        vel_temp3 = vel_temp2.split(',')[0]    #   "Z=0.000,GazeOrigin"     
        vel_value = vel_temp3.split('=')[1]     #   "Z=0.000"
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


def GazeOriginXRIGHT(inputFileContent, outputFile, column0):

    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'COMBINED:{GazeDir' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[20]  # 先提取   例，vel_temp为字符串“X=0.000 Y=0.000 Z=0.000,GazeValid”
        vel_temp2 = vel_temp1.split(' ')[0]     #   "X=0.000"  
        vel_value = vel_temp2.split('=')[1]     
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


def GazeOriginYRIGHT(inputFileContent, outputFile, column0):

    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'COMBINED:{GazeDir' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[20]  # 先提取   例，vel_temp为字符串“X=0.000 Y=0.000 Z=0.000,GazeValid”
        vel_temp2 = vel_temp1.split(' ')[1]     #   "Y=0.000"
        vel_value = vel_temp2.split('=')[1]     
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


def GazeOriginZRIGHT(inputFileContent, outputFile, column0):

   # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'COMBINED:{GazeDir' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[20]  # 先提取   例，vel_temp为字符串“X=0.000 Y=0.000 Z=0.000,GazeValid”
        vel_temp2 = vel_temp1.split(' ')[2]     #   "Z=0.000,GazeValid"
        vel_temp3 = vel_temp2.split(',')[0]    #   "Z=0.000,GazeValid"       
        vel_value = vel_temp3.split('=')[1]     #   "Z=0.000"
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)



def GazeValidRIGHT(inputFileContent, outputFile, column0):

    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'COMBINED:{GazeDir' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[21]  # 先提取   例，vel_temp为字符串“0,EyeOpenness”
        vel_value = vel_temp1.split(',')[0]     
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


def EyeOpennessRIGHT(inputFileContent, outputFile, column0):

    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'COMBINED:{GazeDir' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[22]  # 先提取   例，vel_temp为字符串“0.0000,EyeOpennessValid”
        vel_value = vel_temp1.split(',')[0]     
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


def EyeOpennessValidRIGHT(inputFileContent, outputFile, column0):

   # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'COMBINED:{GazeDir' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[23]  # 先提取   例，vel_temp为字符串“0,PupilDiameter”
        vel_value = vel_temp1.split(',')[0]     
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


def PupilDiameterRIGHT(inputFileContent, outputFile, column0):

   # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'COMBINED:{GazeDir' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[24]  # 先提取   例，vel_temp为字符串“-1.0000,PupilPosition”
        vel_value = vel_temp1.split(',')[0]     
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


def PupilPositionXRIGHT(inputFileContent, outputFile, column0):

   # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'COMBINED:{GazeDir' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[25]  # 先提取   例，vel_temp为字符串“X=0.000 Y=0.000,PupilPositionValid”
        vel_temp2 = vel_temp1.split(' ')[0]     #   "X=0.000"
        vel_value = vel_temp2.split('=')[1]     
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


def PupilPositionYRIGHT(inputFileContent, outputFile, column0):

    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'COMBINED:{GazeDir' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[25]  # 先提取   例，vel_temp为字符串“X=0.000 Y=0.000,PupilPositionValid”
        vel_temp2 = vel_temp1.split(' ')[1]     #   Y=0.000,PupilPositionValid
        vel_temp3 = vel_temp2.split(',')[0]     # "Y=0.000"
        vel_value = vel_temp3.split('=')[1]     
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


def PupilPositionValidRIGHT(inputFileContent, outputFile, column0):

   # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'COMBINED:{GazeDir' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[26]  # 先提取   例，vel_temp为字符串“0,},RIGHT”
        vel_value = vel_temp1.split(',')[0]     
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


def Distance(inputFileContent, outputFile, column0):

    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'FocusInfo:' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[3]  # 先提取   例，vel_temp为字符串 0.0000,HitPoint      
        vel_value = vel_temp1.split(',')[0] 
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


def ActorName(inputFileContent, outputFile, column0):

    # Extract the required inputFileContent from each line
    vel_line = [line for line in inputFileContent.split('\n') if 'FocusInfo:' in line]
    ls = []
    for i in range(len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[6]
        vel_value = vel_temp1.split(',')[0]
        ls.append(vel_value)



    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active

    # Write the inputFileContent to the worksheet
    start_row = 2  # Starting row of the inputFileContent in the worksheet
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    # Save the workbook to a specified location
    wb.save(outputFile)
    print(column0)

def VehicleLocX(inputFileContent, outputFile, column0):

    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'VehicleLoc:' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[2]  # 先提取   例，vel_temp为字符串“X=-142.144 Y=-11825.028 Z=0.174,VehicleRot”
        vel_temp2 = vel_temp1.split(' ')[0]     #   "X=1.000" 
        vel_value = vel_temp2.split('=')[1] 
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


def VehicleLocY(inputFileContent, outputFile, column0):

   # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'VehicleLoc:' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[2]  # 先提取   例，vel_temp为字符串“X=-142.144 Y=-11825.028 Z=0.174,VehicleRot”
        vel_temp2 = vel_temp1.split(' ')[1]     #   "X=1.000"    
        vel_value = vel_temp2.split('=')[1] 
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


def VehicleLocZ(inputFileContent, outputFile, column0):

   # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'VehicleLoc:' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[2]  # 先提取   例，vel_temp为字符串“X=-142.144 Y=-11825.028 Z=0.174,VehicleRot”
        vel_temp2 = vel_temp1.split(' ')[2]     #   "Z=0.174,VehicleRot"
        vel_temp3 = vel_temp2.split(',')[0]     
        vel_value = vel_temp3.split('=')[1] 
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


def VehicleRotP(inputFileContent, outputFile, column0):

    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'VehicleLoc:' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[3]  # 先提取   例，vel_temp为字符串“P=-0.004303 Y=91.715355 R=0.001568,VehicleVel”
        vel_temp2 = vel_temp1.split(' ')[0]     #   "Z=0.174,VehicleRot"    
        vel_value = vel_temp2.split('=')[1] 
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)

def VehicleRotY(inputFileContent, outputFile, column0):

    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'VehicleLoc:' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[3]  # 先提取   例，vel_temp为字符串“P=-0.004303 Y=91.715355 R=0.001568,VehicleVel”
        vel_temp2 = vel_temp1.split(' ')[1]     #   "Z=0.174,VehicleRot"   
        vel_value = vel_temp2.split('=')[1] 
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)

def VehicleRotR(inputFileContent, outputFile, column0):

   # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'VehicleLoc:' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[3]  # 先提取   例，vel_temp为字符串“P=-0.004303 Y=91.715355 R=0.001568,VehicleVel
        vel_temp2 = vel_temp1.split(' ')[2]     #   "Z=0.174,VehicleRot"
        vel_temp3 = vel_temp2.split(',')[0]    
        vel_value = vel_temp3.split('=')[1] 
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)



def VehicleVel(inputFileContent, outputFile, column0):

   # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'VehicleLoc:' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[4]  # 先提取   例，vel_temp为字符串“0.0000,CameraLoc”
        vel_value = vel_temp1.split(',')[0] 
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


def CameraLocX(inputFileContent, outputFile, column0):

    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'VehicleLoc:' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[5]  # 先提取   例，vel_temp为字符串“X=-16.018 Y=-38.137 Z=48.892,CameraRot”
        vel_temp2 = vel_temp1.split(' ')[0]     #   "X=-16.018"  
        vel_value = vel_temp2.split('=')[1] 
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


def CameraLocY(inputFileContent, outputFile, column0):

   # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'VehicleLoc:' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[5]  # 先提取   例，vel_temp为字符串“X=-16.018 Y=-38.137 Z=48.892,CameraRot”
        vel_temp2 = vel_temp1.split(' ')[1]     #   "X=-16.018"  
        vel_value = vel_temp2.split('=')[1] 
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


def CameraLocZ(inputFileContent, outputFile, column0):

    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'VehicleLoc:' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[5]  # 先提取   例，vel_temp为字符串“X=-16.018 Y=-38.137 Z=48.892,CameraRot”
        vel_temp2 = vel_temp1.split(' ')[2]     #   Z=48.892,CameraRot
        vel_temp3 = vel_temp2.split(',')[0]     
        vel_value = vel_temp3.split('=')[1] 
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


def CameraRotP(inputFileContent, outputFile, column0):

    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'VehicleLoc:' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[6]  # 先提取   例，vel_temp为字符串 P=26.265587 Y=-4.180185 R=0.528854,CameraLocAbs
        vel_temp2 = vel_temp1.split(' ')[0]     #   Z=48.892,CameraRot 
        vel_value = vel_temp2.split('=')[1] 
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


def CameraRotY(inputFileContent, outputFile, column0):

    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'VehicleLoc:' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[6]  # 先提取   例，vel_temp为字符串 P=26.265587 Y=-4.180185 R=0.528854,CameraLocAbs
        vel_temp2 = vel_temp1.split(' ')[1]     #   Z=48.892,CameraRot     
        vel_value = vel_temp2.split('=')[1] 
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)



def CameraRotR(inputFileContent, outputFile, column0):

    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'VehicleLoc:' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[6]  # 先提取   例，vel_temp为字符串 P=26.265587 Y=-4.180185 R=0.528854,CameraLocAbs
        vel_temp2 = vel_temp1.split(' ')[2]     #   R=0.528854,CameraLocAbs
        vel_temp3 = vel_temp2.split(',')[0]    
        vel_value = vel_temp3.split('=')[1] 
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)



def CameraLocAbsX(inputFileContent, outputFile, column0):

    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'VehicleLoc:' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[7]  # 先提取   例，vel_temp为字符串 X=-102.107 Y=-11787.821 Z=124.065,CameraRotAbs
        vel_temp2 = vel_temp1.split(' ')[0]     #   R=0.528854,CameraLocAbs  
        vel_value = vel_temp2.split('=')[1] 
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


def CameraLocAbsY(inputFileContent, outputFile, column0):

    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'VehicleLoc:' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[7]  # 先提取   例，vel_temp为字符串 X=-102.107 Y=-11787.821 Z=124.065,CameraRotAbs
        vel_temp2 = vel_temp1.split(' ')[1]     #   R=0.528854,CameraLocAbs
        vel_value = vel_temp2.split('=')[1] 
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)



def CameraLocAbsZ(inputFileContent, outputFile, column0):

    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'VehicleLoc:' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[7]  # 先提取   例，vel_temp为字符串 X=-102.107 Y=-11787.821 Z=124.065,CameraRotAbs
        vel_temp2 = vel_temp1.split(' ')[2]     #   R=0.528854,CameraLocAbs
        vel_temp3 = vel_temp2.split(',')[0]     
        vel_value = vel_temp3.split('=')[1] 
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)



def CameraRotAbsP(inputFileContent, outputFile, column0):

    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'VehicleLoc:' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[8]  # 先提取   例，vel_temp为字符串 P=26.261406 Y=87.536095 R=0.530946,,
        vel_temp2 = vel_temp1.split(' ')[0]     #   R=0.528854,CameraLocAbs     
        vel_value = vel_temp2.split('=')[1] 
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)



def CameraRotAbsY(inputFileContent, outputFile, column0):

   # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'VehicleLoc:' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[8]  # 先提取   例，vel_temp为字符串 P=26.261406 Y=87.536095 R=0.530946,,
        vel_temp2 = vel_temp1.split(' ')[1]     #   R=0.528854,CameraLocAbs  
        vel_value = vel_temp2.split('=')[1] 
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)



def CameraRotAbsR(inputFileContent, outputFile, column0):

    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'VehicleLoc:' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[8]  # 先提取   例，vel_temp为字符串 P=26.261406 Y=87.536095 R=0.530946,
        vel_temp2 = vel_temp1.split(' ')[2]     #   R=0.528854,,
        vel_temp3 = vel_temp2.split(',')[0]  
        vel_value = vel_temp3.split('=')[1] 
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)



def Throttle(inputFileContent, outputFile, column0):

    # 查找VehicleVel所在的行
    vel_line = [line for line in inputFileContent.split('\n') if 'UserInputs:' in line]

    ls = []
    for i in range(0,len(vel_line)):
        vel_temp1 = vel_line[i].split(':')[2]  # 先提取   例，vel_temp为字符串 0.0000,Steering 
        vel_value = vel_temp1.split(',')[0] 
        ls.append(vel_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


def Steering(inputFileContent, outputFile, column0):

    # 查找Turn所在的行
    Turn_line = [line for line in inputFileContent.split('\n') if ',Steering:' in line]

    ls = []
    for i in range(0,len(Turn_line)):
        Turn_temp = Turn_line[i].split(':')[3]  # 先提取   例，Turn_temp为字符串“0.0030,Turn”
        Turn_value = Turn_temp.split(',')[0]     # 再split一下即可
        ls.append(Turn_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)



def Brake(inputFileContent, outputFile, column0):

    # 查找Brake所在的行
    Brake_line = [line for line in inputFileContent.split('\n') if 'Brake:' in line]

    ls = []
    for i in range(0,len(Brake_line)):
        Brake_temp = Brake_line[i].split(':')[4]  # 先提取   例，Brake_temp为字符串“0.0000,ToggledReverse”
        Brake_value = Brake_temp.split(',')[0]     # 再split一下即可
        ls.append(Brake_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)



def ToggledReverse(inputFileContent, outputFile, column0):

    # 查找Brake所在的行
    Brake_line = [line for line in inputFileContent.split('\n') if 'Brake:' in line]

    ls = []
    for i in range(0,len(Brake_line)):
        Brake_temp = Brake_line[i].split(':')[5]  # 先提取   例，Brake_temp为字符串“0.0000,ToggledReverse”
        Brake_value = Brake_temp.split(',')[0]     # 再split一下即可
        ls.append(Brake_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)



def TurnSignalLeft(inputFileContent, outputFile, column0):

    # 查找Brake所在的行
    Brake_line = [line for line in inputFileContent.split('\n') if 'Brake:' in line]

    ls = []
    for i in range(0,len(Brake_line)):
        Brake_temp = Brake_line[i].split(':')[6]  # 先提取   例，Brake_temp为字符串“0.0000,ToggledReverse”
        Brake_value = Brake_temp.split(',')[0]     # 再split一下即可
        ls.append(Brake_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)



def TurnSignalRight(inputFileContent, outputFile, column0):

    # 查找Brake所在的行
    Brake_line = [line for line in inputFileContent.split('\n') if 'Brake:' in line]

    ls = []
    for i in range(0,len(Brake_line)):
        Brake_temp = Brake_line[i].split(':')[7]  # 先提取   例，Brake_temp为字符串“0.0000,ToggledReverse”
        Brake_value = Brake_temp.split(',')[0]     # 再split一下即可
        ls.append(Brake_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)




def HoldHandbrake(inputFileContent, outputFile, column0):

    # 查找Brake所在的行
    Brake_line = [line for line in inputFileContent.split('\n') if 'Brake:' in line]

    ls = []
    for i in range(0,len(Brake_line)):
        Brake_temp = Brake_line[i].split(':')[8]  # 先提取   例，Brake_temp为字符串 0,,
        Brake_value = Brake_temp.split(',')[0]     # 再split一下即可
        ls.append(Brake_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


def Seconds(inputFileContent, outputFile, column0):

    queryInfor = "Frame "

    # 查找Brake所在的行
    Brake_line = [line for line in inputFileContent.split('\n') if queryInfor in line]

    ls = []
    for i in range(0,len(Brake_line)):
        #print(Brake_line[i])
        Brake_value = Brake_line[i].split(' ')[3]  # 先提取    (21134.1, -503.36, -0.612629) Rotation (-0.0657654, 0.382101, -178.825)
        
        # print(Brake_value)

        ls.append(Brake_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


# 输入参数Id为:前方车辆的Id，因为每次实验，车辆Id是随机分配的，需要提前找出前方车辆的Id
def FrontVehicleLocationX(inputFileContent, outputFile, column0, Id):

    queryInfor = "Id: "+ str(Id) + " Location:"

    # 查找Brake所在的行
    Brake_line = [line for line in inputFileContent.split('\n') if queryInfor in line]

    ls = []
    for i in range(0,len(Brake_line)):
        #print(Brake_line[i])
        Brake_temp1 = Brake_line[i].split(':')[2]  # 先提取    (21134.1, -503.36, -0.612629) Rotation (-0.0657654, 0.382101, -178.825)
        #print(Brake_temp1)
        Brake_temp2 = Brake_temp1.split(',')[0]     # 再split一下即可   (21134.1
        #print(Brake_temp2)
        Brake_value = Brake_temp2.split('(')[1]

        ls.append(Brake_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)

def FrontVehicleLocationY(inputFileContent, outputFile, column0, Id):

    queryInfor = "Id: "+ str(Id) + " Location:"

    # 查找Brake所在的行
    Brake_line = [line for line in inputFileContent.split('\n') if queryInfor in line]

    ls = []
    for i in range(0,len(Brake_line)):
        #print(Brake_line[i])
        Brake_temp1 = Brake_line[i].split(':')[2]  # 先提取    (21134.1, -503.36, -0.612629) Rotation (-0.0657654, 0.382101, -178.825)
        #print(Brake_temp1)
        Brake_temp2 = Brake_temp1.split(',')[1]     # 再split一下即可   (21134.1
        #print(Brake_temp2)
        Brake_value = Brake_temp2.split(' ')[1]

        ls.append(Brake_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)

def FrontVehicleLocationZ(inputFileContent, outputFile, column0, Id):

    queryInfor = "Id: "+ str(Id) + " Location:"

    # 查找Brake所在的行
    Brake_line = [line for line in inputFileContent.split('\n') if queryInfor in line]

    ls = []
    for i in range(0,len(Brake_line)):
        #print(Brake_line[i])
        Brake_temp1 = Brake_line[i].split(':')[2]  # 先提取    (21134.1, -503.36, -0.612629) Rotation (-0.0657654, 0.382101, -178.825)
        #print(Brake_temp1)
        Brake_temp2 = Brake_temp1.split(',')[2]     # 再split一下即可    -0.612629) Rotation (-0.0657654
        #print(Brake_temp2)
        Brake_value = Brake_temp2.split(')')[0]

        ls.append(Brake_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = 2  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


def IntersectionVehicleLocationX(inputFileContent, outputFile, column0, Id):

    queryInfor = "Id: "+ str(Id) + " Location:"
    frameQueruInfor = "Frame "

    # 查找Brake所在的行
    # Brake_line = [line for line in inputFileContent.split('\n') if queryInfor in line]

    Brake_line = []
    count, flag = 0, 0
    for line in inputFileContent.split('\n'):
        if frameQueruInfor in line and flag == 0:
            count += 1

        if queryInfor in line:
            Brake_line.append(line)
            flag = 1  # 第一次找到了"Id: "+ str(Id) + " Location:"就记下来
            
    # print("计数器为：", count)


    ls = []
    for i in range(0,len(Brake_line)):
        #print(Brake_line[i])
        Brake_temp1 = Brake_line[i].split(':')[2]  # 先提取    (21134.1, -503.36, -0.612629) Rotation (-0.0657654, 0.382101, -178.825)
        #print(Brake_temp1)
        Brake_temp2 = Brake_temp1.split(',')[0]     # 再split一下即可   (21134.1
        #print(Brake_temp2)
        Brake_value = Brake_temp2.split('(')[1]

        ls.append(Brake_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = count + 1   # 由于start_recording时，AV并没有生成，所以刚开始一段时间是没有AV的  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)

def IntersectionVehicleLocationY(inputFileContent, outputFile, column0, Id):

    queryInfor = "Id: "+ str(Id) + " Location:"
    frameQueruInfor = "Frame "

    # 查找Brake所在的行
    # Brake_line = [line for line in inputFileContent.split('\n') if queryInfor in line]

    Brake_line = []
    count, flag = 0, 0
    for line in inputFileContent.split('\n'):
        if frameQueruInfor in line and flag == 0:
            count += 1

        if queryInfor in line:
            Brake_line.append(line)
            flag = 1  # 第一次找到了"Id: "+ str(Id) + " Location:"就记下来

    ls = []
    for i in range(0,len(Brake_line)):
        #print(Brake_line[i])
        Brake_temp1 = Brake_line[i].split(':')[2]  # 先提取    (21134.1, -503.36, -0.612629) Rotation (-0.0657654, 0.382101, -178.825)
        #print(Brake_temp1)
        Brake_temp2 = Brake_temp1.split(',')[1]     # 再split一下即可   (21134.1
        #print(Brake_temp2)
        Brake_value = Brake_temp2.split(' ')[1]

        ls.append(Brake_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = count + 1  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)

def IntersectionVehicleLocationZ(inputFileContent, outputFile, column0, Id):

    queryInfor = "Id: "+ str(Id) + " Location:"
    frameQueruInfor = "Frame "

    # 查找Brake所在的行
    # Brake_line = [line for line in inputFileContent.split('\n') if queryInfor in line]

    Brake_line = []
    count, flag = 0, 0
    for line in inputFileContent.split('\n'):
        if frameQueruInfor in line and flag == 0:
            count += 1

        if queryInfor in line:
            Brake_line.append(line)
            flag = 1  # 第一次找到了"Id: "+ str(Id) + " Location:"就记下来

    ls = []
    for i in range(0,len(Brake_line)):
        #print(Brake_line[i])
        Brake_temp1 = Brake_line[i].split(':')[2]  # 先提取    (21134.1, -503.36, -0.612629) Rotation (-0.0657654, 0.382101, -178.825)
        #print(Brake_temp1)
        Brake_temp2 = Brake_temp1.split(',')[2]     # 再split一下即可    -0.612629) Rotation (-0.0657654
        #print(Brake_temp2)
        Brake_value = Brake_temp2.split(')')[0]

        ls.append(Brake_value)  # 一次实验全部帧的时间序列数据


    wb = openpyxl.load_workbook(outputFile)
    ws = wb.active
    start_row = count + 1  
    for i in range(len(ls)):
        ws.cell(row=start_row+i, column=column0, value=ls[i])

    wb.save(outputFile)
    print(column0)


def IntersectionVehicleVel(execl_file_path):
    df = pd.read_excel(execl_file_path)

    # 计算指定列之间的差的平方
    diff_x_squared = df['IntersectionVehicleLocationX'].diff().shift(-1) ** 2   # diff为一阶差分，shift(-1)为往上平移一格，也就是对齐操作
    diff_y_squared = df['IntersectionVehicleLocationY'].diff().shift(-1) ** 2
    diff_z_squared = df['IntersectionVehicleLocationZ'].diff().shift(-1) ** 2

    # 计算平方差的总和
    sum_of_squares = diff_x_squared + diff_y_squared + diff_z_squared

    # 计算 'Seconds' 列的差
    diff_seconds = df['Seconds'].diff().shift(-1)

    # 用计算得到的值（平方差总和除以秒数差）填充 'IntersectionVehicleVel(单位:cm/s)' 列
    df['IntersectionVehicleVel(单位:cm/s)'] = np.sqrt(sum_of_squares) / diff_seconds

    # 将更新后的数据框保存到新的 Excel 文件
    df.to_excel(execl_file_path, index=False)


def IntersectionVehicleDistance(execl_file_path):
    df = pd.read_excel(execl_file_path)

    # 计算指定列之间的差的平方
    diff_x_squared = (df['IntersectionVehicleLocationX'] - df['VehicleLocX']) ** 2
    diff_y_squared = (df['IntersectionVehicleLocationY'] - df['VehicleLocY']) ** 2
    diff_z_squared = (df['IntersectionVehicleLocationZ'] - df['VehicleLocZ']) ** 2

    # 计算平方差的总和
    sum_of_squares = diff_x_squared + diff_y_squared + diff_z_squared


    # 用计算得到的值（平方差总和除以秒数差）填充 'IntersectionVehicleVel(单位:cm/s)' 列
    df['IntersectionVehicleDistance(单位:cm)'] = np.sqrt(sum_of_squares)

    # 将更新后的数据框保存到新的 Excel 文件
    df.to_excel(execl_file_path, index=False)


def TimeHeadWay(execl_file_path):
    df = pd.read_excel(execl_file_path)

    df['TimeHeadWay'] = df['IntersectionVehicleDistance(单位:cm)'] / df['VehicleVel(单位:cm/s)']
    # 将更新后的数据框保存到新的 Excel 文件
    df.to_excel(execl_file_path, index=False)


def TimeToCollision(execl_file_path):
    df = pd.read_excel(execl_file_path)

    # 480cm 为特斯拉的车长
    df['TimeToCollision'] = (df['IntersectionVehicleDistance(单位:cm)'] - 480) / (df['VehicleVel(单位:cm/s)'] - df['IntersectionVehicleVel(单位:cm/s)'])
    # 将更新后的数据框保存到新的 Excel 文件
    df.to_excel(execl_file_path, index=False)


# ------------------------------------------------------------------------------------------
# ------------------------------------------------------------------------------------------
# main函数----------------------------------------------------------------------------------
# ------------------------------------------------------------------------------------------
# ------------------------------------------------------------------------------------------

# 记录程序开始时间
start_time = time.time()
print("看清楚了噢，数字表示进度条，数字到69，程序结束")

inputFile = 'C:/Users/11/AppData/Local/CarlaUE4/Saved/wln_20231222_HV_3.txt'   # 每次运行都得修改文件名！！！
outputFile = 'C:/Users/11/AppData/Local/CarlaUE4/Saved/wln_20231222_HV_3.xlsx'

IntersectionVehicleId = 531


if not os.path.exists(outputFile):
    print("Excel文件不存在, 需要创建!")
    workbook = openpyxl.Workbook()
    workbook.save(outputFile)
    print("Excel文件创建完成")
else:
    print("Excel文件已经存在!")
    exit(1)

# 填充表头
string = "TimestampCarla TimestampDevice FrameSequence GazeDirX(COMBINED) GazeDirY(COMBINED) GazeDirZ(COMBINED) GazeOriginX(COMBINED) GazeOriginY(COMBINED) GazeOriginZ(COMBINED) GazeValid(COMBINED) GazeVergence(COMBINED) GazeDirX(LEFT) GazeDirY(LEFT) GazeDirZ(LEFT) GazeOriginX(LEFT) GazeOriginY(LEFT) GazeOriginZ(LEFT) GazeValid(LEFT) EyeOpenness(LEFT) EyeOpennessValid(LEFT) PupilDiameter(LEFT) PupilPositionX(LEFT) PupilPositionY(LEFT) PupilPositionValid(LEFT) GazeDirX(RIGHT) GazeDirY(RIGHT) GazeDirZ(RIGHT) GazeOriginX(RIGHT) GazeOriginY(RIGHT) GazeOriginZ(RIGHT) GazeValid(RIGHT) EyeOpenness(RIGHT) EyeOpennessValid(RIGHT) PupilDiameter(RIGHT) PupilPositionX(RIGHT) PupilPositionY(RIGHT) PupilPositionValid(RIGHT) Distance(焦点物体距离驾驶员的距离，单位:米) ActorName VehicleLocX VehicleLocY VehicleLocZ VehicleRotP VehicleRotY VehicleRotR VehicleVel(单位:cm/s) CameraLocX CameraLocY CameraLocZ CameraRotP CameraRotY CameraRotR CameraLocAbsX CameraLocAbsY CameraLocAbsZ CameraRotAbsP CameraRotAbsY CameraRotAbsR Throttle Steering(范围从[-1,1]，指示[-450°,450°]，无单位) Brake ToggledReverse TurnSignalLeft TurnSignalRight HoldHandbrake Seconds IntersectionVehicleLocationX IntersectionVehicleLocationY IntersectionVehicleLocationZ IntersectionVehicleVel(单位:cm/s) IntersectionVehicleDistance(单位:cm)"
dataNameLs = string.split(" ")
wb = openpyxl.load_workbook(outputFile)
ws = wb.active
start_column =  1
for i in range(len(dataNameLs)):
    ws.cell(row=1, column=start_column+i, value=dataNameLs[i])

wb.save(outputFile)


# 填充数据
with open(inputFile, 'r') as f:
    inputFileContent = f.read()

"""
------------------------------------将txt文件数据导出到excel文件中---------------------------------------
"""

# TimestampCarla
TimestampCarla(inputFileContent,outputFile,1)

# EyeTracker
TimestampDevice(inputFileContent,outputFile,2)
FrameSequence(inputFileContent,outputFile,3)
GazeDirXCOMBINED(inputFileContent,outputFile,4)
GazeDirYCOMBINED(inputFileContent,outputFile,5)
GazeDirZCOMBINED(inputFileContent,outputFile,6) 
GazeOriginXCOMBINED(inputFileContent,outputFile,7)
GazeOriginYCOMBINED(inputFileContent,outputFile,8)
GazeOriginZCOMBINED(inputFileContent,outputFile,9)
GazeValidCOMBINED(inputFileContent,outputFile,10)
GazeVergenceCOMBINED(inputFileContent,outputFile,11) 

GazeDirXLEFT(inputFileContent,outputFile,12) 
GazeDirYLEFT(inputFileContent,outputFile,13)
GazeDirZLEFT(inputFileContent,outputFile,14)
GazeOriginXLEFT(inputFileContent,outputFile,15)
GazeOriginYLEFT(inputFileContent,outputFile,16)
GazeOriginZLEFT(inputFileContent,outputFile,17)
GazeValidLEFT(inputFileContent,outputFile,18) 
EyeOpennessLEFT(inputFileContent,outputFile,19)
EyeOpennessValidLEFT(inputFileContent,outputFile,20)
PupilDiameterLEFT(inputFileContent,outputFile,21)
PupilPositionXLEFT(inputFileContent,outputFile,22)
PupilPositionYLEFT(inputFileContent,outputFile,23)
PupilPositionValidLEFT(inputFileContent,outputFile,24) 


GazeDirXRIGHT(inputFileContent,outputFile,25) 
GazeDirYRIGHT(inputFileContent,outputFile,26)
GazeDirZRIGHT(inputFileContent,outputFile,27)
GazeOriginXRIGHT(inputFileContent,outputFile,28)
GazeOriginYRIGHT(inputFileContent,outputFile,29)
GazeOriginZRIGHT(inputFileContent,outputFile,30)
GazeValidRIGHT(inputFileContent,outputFile,31) 


EyeOpennessRIGHT(inputFileContent,outputFile,32)
EyeOpennessValidRIGHT(inputFileContent,outputFile,33)
PupilDiameterRIGHT(inputFileContent,outputFile,34)
PupilPositionXRIGHT(inputFileContent,outputFile,35)
PupilPositionYRIGHT(inputFileContent,outputFile,36)
PupilPositionValidRIGHT(inputFileContent,outputFile,37)  


# FocusInfo
Distance(inputFileContent,outputFile,38) 
ActorName(inputFileContent,outputFile,39)

# EgoVariables
VehicleLocX(inputFileContent,outputFile,40)
VehicleLocY(inputFileContent,outputFile,41)
VehicleLocZ(inputFileContent,outputFile,42)
VehicleRotP(inputFileContent,outputFile,43)
VehicleRotY(inputFileContent,outputFile,44) 
VehicleRotR(inputFileContent,outputFile,45)
VehicleVel(inputFileContent,outputFile,46)
CameraLocX(inputFileContent,outputFile,47)
CameraLocY(inputFileContent,outputFile,48)
CameraLocZ(inputFileContent,outputFile,49)
CameraRotP(inputFileContent,outputFile,50)
CameraRotY(inputFileContent,outputFile,51)
CameraRotR(inputFileContent,outputFile,52)
CameraLocAbsX(inputFileContent,outputFile,53)
CameraLocAbsY(inputFileContent,outputFile,54)
CameraLocAbsZ(inputFileContent,outputFile,55)
CameraRotAbsP(inputFileContent,outputFile,56)
CameraRotAbsY(inputFileContent,outputFile,57)
CameraRotAbsR(inputFileContent,outputFile,58)

# UserInputs
Throttle(inputFileContent,outputFile,59)
Steering(inputFileContent,outputFile,60)
Brake(inputFileContent,outputFile,61)
ToggledReverse(inputFileContent,outputFile,62)
TurnSignalLeft(inputFileContent,outputFile,63)
TurnSignalRight(inputFileContent,outputFile,64)
HoldHandbrake(inputFileContent,outputFile,65)  

# 时间信息(和位移相结合，来计算速度)
Seconds(inputFileContent,outputFile,66)

# FrontVehicleId = 619   #######!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!一定记得每次实验都得修改它
# 前车位置信息
# FrontVehicleLocationX(inputFileContent,outputFile,67,FrontVehicleId)
#FrontVehicleLocationY(inputFileContent,outputFile,68,FrontVehicleId)
# FrontVehicleLocationZ(inputFileContent,outputFile,69,FrontVehicleId)

# 前方交叉口车辆位置信息(AV和HV)
# IntersectionVehicleId = 516    #######!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!一定记得每次实验都得修改它
IntersectionVehicleLocationX(inputFileContent,outputFile,67,IntersectionVehicleId)
IntersectionVehicleLocationY(inputFileContent,outputFile,68,IntersectionVehicleId)
IntersectionVehicleLocationZ(inputFileContent,outputFile,69,IntersectionVehicleId)



"""
-----------------------------对excel进行额外的数据处理------------------------------------
"""
IntersectionVehicleVel(outputFile)
IntersectionVehicleDistance(outputFile)

TimeHeadWay(outputFile)
TimeToCollision(outputFile)


# 记录程序结束时间
end_time = time.time()

# 计算程序运行时间
run_time = end_time - start_time

print("程序运行时间:", run_time, "秒")
print("以上格式看得不爽？看看下面这个")
print("程序运行时间:", run_time // 60, "分", run_time-(run_time//60*60), "秒")







