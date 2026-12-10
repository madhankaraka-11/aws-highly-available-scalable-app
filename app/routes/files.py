
import os
from fastapi import APIRouter,UploadFile,File,HTTPException
from app.s3_service import upload_file_to_s3

router=APIRouter(prefix="/files",tags=["files"])
@router.post("/upload")
def upload_file(file:UploadFile=File(...)):
    try:
        filename=os.path.basename(file.filename)
        if not filename:
            raise HTTPException(
                status_code=404,
                detail="Invalid file name"
            )
        result=upload_file_to_s3(file.file,filename)
        return result

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
    finally:
            file.file.close()

